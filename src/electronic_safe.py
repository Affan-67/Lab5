from time import sleep

from hal import hal_buzzer as buzzer
from hal import hal_keypad as keypad
from hal import hal_lcd as LCD

CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3

lcd = None
entered_pin = ""
wrong_count = 0
locked_out = False  # True once the safe is unlocked or disabled


def show(line1, line2=""):
    lcd.lcd_clear()
    lcd.lcd_display_string(line1, 1)
    if line2:
        lcd.lcd_display_string(line2, 2)


def show_enter_pin():
    show("Safe Lock", "Enter PIN: ")  # REQ-01


# Call back function invoked when any key on keypad is pressed
def key_pressed(key):
    global entered_pin, wrong_count, locked_out

    # Ignore * and # (they are text), and ignore keys when finished
    if locked_out or not isinstance(key, int):
        return

    entered_pin += str(key)
    # REQ-02: show * instead of the digit
    lcd.lcd_display_string("Enter PIN: " + "*" * len(entered_pin), 2)

    if len(entered_pin) < 4:
        return

    sleep(0.5)  # let the user see the 4th *

    if entered_pin == CORRECT_PIN:
        locked_out = True
        show("Safe Unlocked")  # REQ-03
    else:
        wrong_count += 1
        if wrong_count >= MAX_ATTEMPTS:
            locked_out = True
            show("Safe Disabled")  # REQ-05
            buzzer.turn_on_with_timer(1)
        else:
            show("Wrong PIN")  # REQ-04
            buzzer.turn_on_with_timer(1)
            sleep(1)  # 2 seconds in total
            show_enter_pin()

    entered_pin = ""


def main():
    global lcd

    lcd = LCD.lcd()
    buzzer.init()
    show_enter_pin()

    keypad.init(key_pressed)
    keypad.get_key()  # scans forever


# Main entry point
if __name__ == "__main__":
    main()
