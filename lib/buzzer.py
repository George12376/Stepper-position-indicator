"""Modul pro neblokujici ovladani pasivniho bzucaku pres PWM."""

from machine import Pin, PWM


class Buzzer:
    """Generuje kratke tony na pasivnim bzucaku bez blokovani hlavni smycky."""

    def __init__(self, pin):
        """Inicializuje PWM na zadanem pinu."""
        self.pwm = PWM(Pin(pin))
        self.pwm.duty_u16(0)
        self._ticks_left = 0
        self._freq = 2000

    def beep(self, freq=2000, ticks=8):
        """
        Naplanuje pipnuti o zadane frekvenci a delce.

        :param freq: Frekvence tonu v Hz.
        :param ticks: Pocet 20ms tiku, po ktere ma bzucak znit.
        """
        self._freq = freq
        self._ticks_left = ticks

    def update(self):
        """Aktualizuje stav bzucaku (volat kazdych 20 ms)."""
        if self._ticks_left > 0:
            self.pwm.freq(self._freq)
            self.pwm.duty_u16(32768)
            self._ticks_left -= 1
        else:
            self.pwm.duty_u16(0)
