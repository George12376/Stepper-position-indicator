"""Modul pro stavovou indikaci pomocí dvoubarevné (R/G) RGB LED přes PWM."""

from machine import Pin, PWM


class StatusLED:
    """Zobrazuje zvolenou rychlost (zelená/žlutá/oranžová) nebo bliká červeně."""

    def __init__(self, r_pin, g_pin):
        """Inicializuje PWM kanály pro červenou a zelenou složku LED."""
        self.r = PWM(Pin(r_pin))
        self.g = PWM(Pin(g_pin))
        self.r.freq(1000)
        self.g.freq(1000)
        self._blink_counter = 0
        self._blink_on = False

    def update(self, motor_enabled: bool, speed_idx: int):
        """
        Aktualizuje barvu nebo blikání LED (volat každých 100 ms).

        :param motor_enabled: True pokud je driver motoru aktivní.
        :param speed_idx: Index zvolené rychlosti (0 = nízká, 1 = střední, 2 = vysoká).
        """
        if not motor_enabled:
            self._blink_counter += 1
            if self._blink_counter >= 5:  # 5 * 100 ms = 500 ms
                self._blink_counter = 0
                self._blink_on = not self._blink_on
            self.r.duty_u16(65535 if self._blink_on else 0)
            self.g.duty_u16(0)
        else:
            self._blink_counter = 0
            if speed_idx == 0:      # Nejnižší -> Zelená
                self.r.duty_u16(0)
                self.g.duty_u16(65535)
            elif speed_idx == 1:    # Střední -> Žlutá
                self.r.duty_u16(65535)
                self.g.duty_u16(65535)
            else:                   # Nejrychlejší -> Oranžová
                self.r.duty_u16(65535)
                self.g.duty_u16(18000)