from time import sleep

from hal import hal_adc as adc
from hal import hal_servo as servo

POT_CHANNEL = 1  # potentiometer is on ADC channel 1


# Figure 3: ADC 0 -> 180 deg, ADC 1023 -> 0 deg, straight line
def adc_to_angle(adc_value):
    return 180 - (adc_value * 180 / 1023)


def main():
    # Initialize once
    adc.init()
    servo.init()

    while True:
        adc_value = adc.get_adc_value(POT_CHANNEL)
        angle = adc_to_angle(adc_value)
        print("ADC = " + str(adc_value) + ", angle = " + str(round(angle)))

        servo.set_servo_position(angle)
        sleep(0.1)


# Main entry point
if __name__ == "__main__":
    main()
