"""Modul pro stavovou indikaci pomoci dvoubarevne (R/G) RGB LED pres PWM."""

from machine import Pin, PWM


class StatusLED:
    """Zobrazuje zvolenou rychlost (zelena/zluta/oranzova) nebo blika cervene."""

    def __init__(self, r_pin, g_pin):
        """Inicializuje PWM kanaly pro cervenou a zelenou slozku LED."""
        self.r = PWM(Pin(r_pin))
        self.g = PWM(Pin(g_pin))
        self.r.freq(1000)
        self.g.freq(1000)
        self._blink_counter = 0
        self._blink_on = False

    def update(self, motor_enabled: bool, speed_idx: int):
        """
        Aktualizuje barvu nebo blikani LED (volat kazdych 100 ms).

        :param motor_enabled: True pokud je driver motoru aktivni.
        :param speed_idx: Index zvolene rychlosti (0 = nizka, 1 = stredni, 2 = vysoka).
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
            if speed_idx == 0:      # Nejnizsi -> Zelena
                self.r.duty_u16(0)
                self.g.duty_u16(65535)
            elif speed_idx == 1:    # Stredni -> Zluta
                self.r.duty_u16(65535)
                self.g.duty_u16(65535)
            else:                   # Nejrychlejsi -> Oranzova
                self.r.duty_u16(65535)
                self.g.duty_u16(18000)
