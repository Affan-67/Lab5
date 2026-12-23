import led_control
from threading import Thread
from hal import hal_keypad as keypad
from hal import hal_lcd as LCD


lcd = LCD.lcd()


# Show "LED Control" on line 1 and the given status on line 2
def show_status(status):
    lcd.lcd_clear()
    lcd.lcd_display_string("LED Control", 1)
    lcd.lcd_display_string(status, 2)


# Call back function invoked when any key on keypad is pressed
def key_pressed(key):
    print(key)

    if key == 1:  # REQ-02: blink every 1 second
        led_control.delay = 1
        show_status("Blink LED")
    elif key == 0:  # REQ-03: LED off
        led_control.delay = 0
        show_status("OFF LED")
    # REQ-04: any other key changes nothing


def main():
    # REQ-01: LED off and menu shown at start
    led_control.led_control_init()
    show_status("0:Off 1:Blink")

    # Initialize the HAL keypad driver
    keypad.init(key_pressed)

    # Start the keypad scanning loop in a new thread
    keypad_thread = Thread(target=keypad.get_key)
    keypad_thread.start()


# Main entry point
if __name__ == "__main__":
    main()
