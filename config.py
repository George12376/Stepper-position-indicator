"""Konfigurace pinů a parametrů systému Stepper Position Indicator."""

# --- Piny: OLED displej SSD1306 (I2C0) ---
OLED_I2C_ID = 0
OLED_I2C_SDA = 4    # SDA / DATA -> GPIO4 (fyzický pin 6)
OLED_I2C_SCL = 5    # SCL / CLK  -> GPIO5 (fyzický pin 7)
OLED_I2C_ADDR = 0x3C

# --- Piny: RGB LED (společná katoda, jen R a G přes odpory) ---
PIN_LED_R = 0       # GPIO0 (fyzický pin 1)
PIN_LED_G = 1       # GPIO1 (fyzický pin 2)

# --- Piny: Rotační enkodér KY-040 ---
PIN_ENC_SW = 7      # GPIO7 (fyzický pin 10)
PIN_ENC_DT = 8      # GPIO8 (fyzický pin 11)
PIN_ENC_CLK = 9     # GPIO9 (fyzický pin 12)

# --- Piny: Bzučák a koncový spínač (homing) ---
PIN_BUZZER = 13     # GPIO13 (fyzický pin 17)
PIN_ENDSTOP = 15    # GPIO15 (fyzický pin 20)

# --- Piny: Driver A4988 ---
PIN_STEPPER_DIR = 16    # GPIO16 (fyzický pin 21)
PIN_STEPPER_STEP = 17   # GPIO17 (fyzický pin 22)
PIN_STEPPER_EN = 18     # GPIO18 (fyzický pin 24)
PIN_STEPPER_SLEEP = 19  # GPIO19 (fyzický pin 25)
PIN_STEPPER_RESET = 20  # GPIO20 (fyzický pin 26)
PIN_STEPPER_MS2 = 21    # GPIO21 (fyzický pin 27)
PIN_STEPPER_MS3 = 22    # GPIO22 (fyzický pin 29)
PIN_STEPPER_MS1 = 26    # GPIO26 (fyzický pin 31)

# --- Parametry pohybu ---
STEPS_PER_REV = 800   # 1/4 mikrokrokování = 800 kroků na 360°
MAX_STEPS = 760       # Bezpečný rozsah (~342°), aby ručička nenarazila do spínače
STEPS_PER_CLICK = 10  # Změna kroků na jeden klik enkodéru

# Rychlosti: (název, cílová pauza mezi kroky v ms)
SPEEDS = [
    ("Nizka", 8),    # 125 Hz
    ("Stredni", 3),  # ~333 Hz
    ("Vysoka", 1),   # 1000 Hz
]
