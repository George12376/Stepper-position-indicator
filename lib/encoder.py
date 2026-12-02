"""Ovladac rotacniho enkoderu KY-040 se softwarovym debouncem (Grayuv kod + filtr tlacitka)."""

from machine import Pin, disable_irq, enable_irq

# Kvadraturni prechodova tabulka: index = (stary_stav << 2) | novy_stav
# Zakmity kontaktu prictou +1 a okamzite -1, takze se samy vyrusi.
_TRANSITIONS = (
    0,  1, -1,  0,
   -1,  0,  0,  1,
    1,  0,  0, -1,
    0, -1,  1,  0,
)


class RotaryEncoder:
    """Cteni KY-040 pres kvadraturni stavovy automat (CLK/DT) a debouncovane tlacitko (SW)."""

    def __init__(
        self,
        pin_clk: int,
        pin_dt: int,
        pin_sw: int,
        steps_per_click: int = 10,
        transitions_per_click: int = 4,
        debounce_ms: int = 30,
        long_press_ms: int = 600,
    ):
        self._clk = Pin(pin_clk, Pin.IN, Pin.PULL_UP)
        self._dt = Pin(pin_dt, Pin.IN, Pin.PULL_UP)
        self._sw = Pin(pin_sw, Pin.IN, Pin.PULL_UP)

        self._steps_per_click = steps_per_click
        self._tpc = transitions_per_click

        # Stav otaceni
        self._state = (self._clk.value() << 1) | self._dt.value()
        self._sub_steps = 0
        self._delta = 0

        # Stav tlacitka a 30ms debounce
        self._debounce_ms = debounce_ms
        self._long_press_ms = long_press_ms
        self._btn_stable = False
        self._btn_last_raw = False
        self._btn_debounce_acc = 0
        self._btn_hold_ms = 0
        self._btn_long_fired = False

        trig = Pin.IRQ_RISING | Pin.IRQ_FALLING
        self._clk.irq(trigger=trig, handler=self._irq_handler)
        self._dt.irq(trigger=trig, handler=self._irq_handler)

    def _irq_handler(self, _pin):
        new_state = (self._clk.value() << 1) | self._dt.value()
        if new_state == self._state:
            return
        step = _TRANSITIONS[(self._state << 2) | new_state]
        self._state = new_state
        if step != 0:
            self._sub_steps += step
            if self._sub_steps >= self._tpc:
                self._delta += self._steps_per_click
                self._sub_steps -= self._tpc
            elif self._sub_steps <= -self._tpc:
                self._delta -= self._steps_per_click
                self._sub_steps += self._tpc

    def get_delta(self) -> int:
        """Bezpecne precte nasbiranou zmenu kroku od posledniho volani a vynuluje ji."""
        irq_state = disable_irq()
        delta = self._delta
        self._delta = 0
        enable_irq(irq_state)
        return delta

    def poll_button(self, poll_ms: int = 10):
        """Neblokujici cteni tlacitka SW s debouncem. Vraci 'short', 'long' nebo None."""
        raw_pressed = self._sw.value() == 0

        if raw_pressed != self._btn_last_raw:
            self._btn_last_raw = raw_pressed
            self._btn_debounce_acc = 0
        elif raw_pressed != self._btn_stable:
            self._btn_debounce_acc += poll_ms
            if self._btn_debounce_acc >= self._debounce_ms:
                self._btn_stable = raw_pressed
                if self._btn_stable:
                    self._btn_hold_ms = 0
                    self._btn_long_fired = False
                else:
                    if not self._btn_long_fired:
                        return "short"

        if self._btn_stable and not self._btn_long_fired:
            self._btn_hold_ms += poll_ms
            if self._btn_hold_ms >= self._long_press_ms:
                self._btn_long_fired = True
                return "long"

        return None
