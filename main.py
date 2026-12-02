"""Hlavni aplikacni smycka projektu Stepper Position Indicator."""

try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

from machine import Pin, I2C
import config
from stepper import StepperMotor
from encoder import RotaryEncoder
from buzzer import Buzzer
from status_led import StatusLED
from ssd1306 import SSD1306_I2C


def init_display():
    """Inicializuje OLED displej pres I2C; pri chybe vypise varovani."""
    try:
        i2c = I2C(
            config.OLED_I2C_ID,
            sda=Pin(config.OLED_I2C_SDA),
            scl=Pin(config.OLED_I2C_SCL),
            freq=100_000,  # Snizeno z 400 kHz kvuli odolnosti proti ruseni od motoru
        )
        return SSD1306_I2C(
            128, 64, i2c,
            addr=config.OLED_I2C_ADDR,
            rotate=False,  # Pokud bude obraz v 3D drzaku vzhuru nohama, zmen na True
        )
    except Exception as e:
        print("CHYBA: OLED displej nebyl nalezen:", e)
        return None


# --- Inicializace komponent ---
oled = init_display()
motor = StepperMotor(
    config.PIN_STEPPER_DIR, config.PIN_STEPPER_STEP, config.PIN_STEPPER_EN,
    config.PIN_STEPPER_SLEEP, config.PIN_STEPPER_RESET,
    config.PIN_STEPPER_MS1, config.PIN_STEPPER_MS2, config.PIN_STEPPER_MS3,
    max_steps=config.MAX_STEPS,
)
encoder = RotaryEncoder(
    config.PIN_ENC_CLK, config.PIN_ENC_DT, config.PIN_ENC_SW,
    config.STEPS_PER_CLICK,
)
buzzer = Buzzer(config.PIN_BUZZER)
led = StatusLED(config.PIN_LED_R, config.PIN_LED_G)
endstop = Pin(config.PIN_ENDSTOP, Pin.IN, Pin.PULL_UP)

speed_idx = 0

# Automaticka kalibrace (homing) pri startu
if endstop.value() == 0:
    motor.finish_homing()
else:
    motor.start_homing()


# --- Asynchronni ulohy ---
async def task_motor():
    """Rizeni kroku motoru a predavani zmen z enkoderu (125-1000 Hz)."""
    while True:
        delta = encoder.get_delta()
        if delta != 0:
            motor.add_target(delta)
        delay_ms = motor.step_towards_target(config.SPEEDS[speed_idx][1])
        await asyncio.sleep_ms(delay_ms)


async def task_buttons():
    """Kontrola tlacitka enkoderu a koncoveho spinace (100 Hz / 10 ms)."""
    global speed_idx
    endstop_last = endstop.value()

    while True:
        event = encoder.poll_button(poll_ms=10)
        if event == "long":
            enabled = motor.toggle_enabled()
            buzzer.beep(freq=2200 if enabled else 1200, ticks=8)
        elif event == "short":
            speed_idx = (speed_idx + 1) % len(config.SPEEDS)

        endstop_now = endstop.value()
        if endstop_now == 0 and endstop_last == 1:
            if motor.homing:
                motor.finish_homing()
                buzzer.beep(freq=2000, ticks=6)
            else:
                motor.finish_homing()
        endstop_last = endstop_now

        await asyncio.sleep_ms(10)


async def task_oled():
    """Prekresleni OLED displeje kazdych 150 ms (~6,7 Hz), jen pri zmene."""
    last_state = None

    while True:
        if oled is not None:
            state = (motor.current_pos, motor.target_pos, motor.enabled, motor.homing, speed_idx)
            if state != last_state:
                oled.fill(0)
                if motor.homing:
                    oled.text("KALIBRACE...", 0, 20)
                    oled.text("Hledam nulu", 0, 36)
                else:
                    cil_deg = int(motor.target_pos * 360 / config.STEPS_PER_REV)
                    akt_deg = int(motor.current_pos * 360 / config.STEPS_PER_REV)
                    oled.text("STAV: " + ("ZAPNUTO" if motor.enabled else "VYPNUTO"), 0, 0)
                    oled.text("Cil: {} ({}st)".format(motor.target_pos, cil_deg), 0, 18)
                    oled.text("Akt: {} ({}st)".format(motor.current_pos, akt_deg), 0, 32)
                    oled.text("Rych: {}".format(config.SPEEDS[speed_idx][0]), 0, 50)
                try:
                    oled.show()
                    last_state = state
                except OSError:
                    # Ruseni na I2C - program nespadne, prekresleni se zkusi znovu za 150 ms
                    pass
        await asyncio.sleep_ms(150)


async def task_led():
    """Aktualizace stavove RGB LED kazdych 100 ms (10 Hz)."""
    while True:
        led.update(motor.enabled, speed_idx)
        await asyncio.sleep_ms(100)


async def task_buzzer():
    """Aktualizace neblokujiciho bzucaku kazdych 20 ms (50 Hz)."""
    while True:
        buzzer.update()
        await asyncio.sleep_ms(20)


async def main():
    """Spusti vsechny soubezne ulohy systemu."""
    await asyncio.gather(
        task_motor(),
        task_buttons(),
        task_oled(),
        task_led(),
        task_buzzer(),
    )


asyncio.run(main())
