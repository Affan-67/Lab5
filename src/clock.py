import time
from threading import Thread

from hal import hal_lcd as LCD


def clock_thread(lcd):
    show_colon = True

    while True:
        local_time = time.localtime()  # get struct_time

        # REQ-02: only the colons on line 1 blink
        if show_colon:
            time_string = time.strftime("%H:%M:%S", local_time)
        else:
            time_string = time.strftime("%H %M %S", local_time)
        date_string = time.strftime("%d:%m:%Y", local_time)

        # REQ-01: time on line 1, date on line 2
        lcd.lcd_display_string(time_string, 1)
        lcd.lcd_display_string(date_string, 2)

        show_colon = not show_colon

        # Wait until the next full second, so no second is skipped
        time.sleep(1 - time.time() % 1)


def main():
    lcd = LCD.lcd()
    lcd.lcd_clear()

    t1 = Thread(target=clock_thread, args=(lcd,))
    t1.start()


# Main entry point
if __name__ == "__main__":
    main()
