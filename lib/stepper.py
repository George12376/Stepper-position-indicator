"""Modul pro rizeni krokoveho motoru pres driver A4988."""

import time
from machine import Pin


class StepperMotor:
    """Ridi polohu, smer, homing, mikrokrokovani a akceleraci krokoveho motoru."""

    def __init__(self, dir_pin, step_pin, en_pin, sleep_pin, reset_pin, ms1, ms2, ms3, max_steps=760):
        """Inicializuje piny driveru A4988 a nastavi 1/4 mikrokrokovani (800 SPR)."""
        self.dir = Pin(dir_pin, Pin.OUT)
        self.step = Pin(step_pin, Pin.OUT)
        self.en = Pin(en_pin, Pin.OUT)
        self.sleep = Pin(sleep_pin, Pin.OUT)
        self.reset = Pin(reset_pin, Pin.OUT)

        # 1/4 kroku: MS1=0, MS2=1, MS3=0
        Pin(ms1, Pin.OUT).value(0)
        Pin(ms2, Pin.OUT).value(1)
        Pin(ms3, Pin.OUT).value(0)

        self.sleep.value(1)
        self.reset.value(1)

        self.max_steps = max_steps
        self.current_pos = 0
        self.target_pos = 0
        self.enabled = True
        self.homing = False
        self._current_delay = 8.0
        self.set_enabled(True)

    def set_enabled(self, state: bool):
        """Zapne nebo vypne silovou cast driveru (ENABLE je aktivni v LOW)."""
        self.enabled = state
        self.en.value(0 if state else 1)

    def toggle_enabled(self) -> bool:
        """Prepne stav zapnuti driveru a vrati novy stav."""
        self.set_enabled(not self.enabled)
        return self.enabled

    def start_homing(self):
        """Spusti vyhledavani nulove polohy smerem ke koncovemu spinaci."""
        self.set_enabled(True)
        self.homing = True

    def finish_homing(self):
        """Ukonci homing pri stisku spinace a nastavi referencni nulu."""
        self.homing = False
        self.current_pos = 0
        self.target_pos = 0

    def add_target(self, delta: int):
        """Posune cilovou polohu v bezpecnem rozsahu 0 az max_steps."""
        if not self.homing:
            self.target_pos = max(0, min(self.max_steps, self.target_pos + delta))

    def _pulse_step(self):
        """Vygeneruje jeden krok pulzem pro driver A4988."""
        self.step.value(1)
        time.sleep_us(2)
        self.step.value(0)

    def step_towards_target(self, target_delay_ms: int) -> int:
        """
        Provede jeden krok motoru (v rezimu homing nebo k cilove poloze).

        :param target_delay_ms: Cilova prodleva mezi kroky v ms.
        :return: Doporucena doba cekani do dalsiho kroku v ms.
        """
        if not self.enabled:
            self._current_delay = 8.0
            return 10

        # Rezim hledani nuly (pomalu se otaci smerem ke spinaci)
        if self.homing:
            self.dir.value(0)  # Pokud se na realnem motoru toci od spinace, zmen na 1
            self._pulse_step()
            return 8

        # Bezny pohyb na cilovou pozici
        if self.current_pos == self.target_pos:
            self._current_delay = 8.0
            return 5

        if self.target_pos > self.current_pos:
            self.dir.value(1)
            self.current_pos += 1
        else:
            self.dir.value(0)
            self.current_pos -= 1

        self._pulse_step()

        if self._current_delay > target_delay_ms:
            self._current_delay = max(target_delay_ms, self._current_delay - 0.5)
        else:
            self._current_delay = target_delay_ms

        return int(self._current_delay)
