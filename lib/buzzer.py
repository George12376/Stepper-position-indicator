"""Modul pro neblokující ovládání pasivního bzučáku přes PWM."""

from machine import Pin, PWM


class Buzzer:
    """Generuje krátké tóny na pasivním bzučáku bez blokování hlavní smyčky."""

    def __init__(self, pin):
        """Inicializuje PWM na zadaném pinu."""
        self.pwm = PWM(Pin(pin))
        self.pwm.duty_u16(0)
        self._ticks_left = 0
        self._freq = 2000

    def beep(self, freq=2000, ticks=8):
        """
        Naplánuje pípnutí o zadané frekvenci a délce.

        :param freq: Frekvence tónu v Hz.
        :param ticks: Počet 20ms tiků, po které má bzučák znít.
        """
        self._freq = freq
        self._ticks_left = ticks

    def update(self):
        """Aktualizuje stav bzučáku (volat každých 20 ms)."""
        if self._ticks_left > 0:
            self.pwm.freq(self._freq)
            self.pwm.duty_u16(32768)
            self._ticks_left -= 1
        else:
            self.pwm.duty_u16(0)