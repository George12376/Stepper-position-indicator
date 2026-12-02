"""Konfigurace pinu a parametru systemu Stepper Position Indicator."""

# --- Piny: OLED displej SSD1306 (I2C0) ---
OLED_I2C_ID = 0
OLED_I2C_SDA = 4    # SDA / DATA -> GPIO4 (fyzicky pin 6)
OLED_I2C_SCL = 5    # SCL / CLK  -> GPIO5 (fyzicky pin 7)
OLED_I2C_ADDR = 0x3C

# --- Piny: RGB LED (spolecna katoda, jen R a G pres odpory) ---
PIN_LED_R = 0       # GPIO0 (fyzicky pin 1)
PIN_LED_G = 1       # GPIO1 (fyzicky pin 2)

# --- Piny: Rotacni enkoder KY-040 ---
PIN_ENC_SW = 7      # GPIO7 (fyzicky pin 10)
PIN_ENC_DT = 8      # GPIO8 (fyzicky pin 11)
PIN_ENC_CLK = 9     # GPIO9 (fyzicky pin 12)

# --- Piny: Bzucak a koncovy spinac (homing) ---
PIN_BUZZER = 13     # GPIO13 (fyzicky pin 17)
PIN_ENDSTOP = 15    # GPIO15 (fyzicky pin 20)

# --- Piny: Driver A4988 ---
PIN_STEPPER_DIR = 16    # GPIO16 (fyzicky pin 21)
PIN_STEPPER_STEP = 17   # GPIO17 (fyzicky pin 22)
PIN_STEPPER_EN = 18     # GPIO18 (fyzicky pin 24)
PIN_STEPPER_SLEEP = 19  # GPIO19 (fyzicky pin 25)
PIN_STEPPER_RESET = 28  # GPIO28 (fyzicky pin 26)
PIN_STEPPER_MS2 = 21    # GPIO21 (fyzicky pin 27)
PIN_STEPPER_MS3 = 22    # GPIO22 (fyzicky pin 29)
PIN_STEPPER_MS1 = 26    # GPIO26 (fyzicky pin 31)

# --- Parametry pohybu ---
STEPS_PER_REV = 800   # 1/4 mikrokrokovani = 800 kroku na 360°
MAX_STEPS = 760       # Bezpecny rozsah (~342°), aby rucicka nenarazila do spinace
STEPS_PER_CLICK = 10  # Zmena kroku na jeden klik enkoderu

# Rychlosti: (nazev, cilova pauza mezi kroky v ms)
SPEEDS = [
    ("Nizka", 8),    # 125 Hz
    ("Stredni", 3),  # ~333 Hz
    ("Vysoka", 1),   # 1000 Hz
]
