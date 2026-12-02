from machine import Pin, PWM
import time


def test_rgb_stavy():
    print("Test stavu RGB LED spusten (ukoncis pres Ctrl+C)")

    # Inicializace aktivnich barevnych kanalu na GPIO0 (R) a GPIO1 (G)
    r_pwm = PWM(Pin(0), freq=1000)  # cervena (GPIO0)
    g_pwm = PWM(Pin(1), freq=1000)  # zelena (GPIO1)

    def nastav_barvu(r_duty, g_duty):
        # Nastaveni stridy primo v rozsahu 0-65535 (shodne se StatusLED)
        r_pwm.duty_u16(r_duty)
        g_pwm.duty_u16(g_duty)

    try:
        while True:
            # 1. Cervena blika -> Ovladac motoru vypnuty
            print("Stav: Ovladac motoru vypnuty (Cervena blika)")
            for _ in range(4):
                nastav_barvu(65535, 0)
                time.sleep(0.5)
                nastav_barvu(0, 0)
                time.sleep(0.5)

            # 2. Zelena -> Nejnizsi rychlost
            print("Stav: Nejnizsi rychlost (Zelena)")
            nastav_barvu(0, 65535)
            time.sleep(2)

            # 3. Zluta -> Stredni rychlost
            print("Stav: Stredni rychlost (Zluta)")
            nastav_barvu(65535, 65535)
            time.sleep(2)

            # 4. Oranzova -> Nejvyssi rychlost
            print("Stav: Nejvyssi rychlost (Oranzova)")
            nastav_barvu(65535, 18000)
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nTest ukoncen.")
        nastav_barvu(0, 0)
        r_pwm.deinit()
        g_pwm.deinit()


if __name__ == "__main__":
    test_rgb_stavy()
