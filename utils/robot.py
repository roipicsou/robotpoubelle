from motor import Motor
from time import sleep

class Robot :
    def __init__(self, pina1, pinb1, pwm1, pina2, pinb2, pwm2):
        self.MOTORA = Motor(pina1, pinb1, pwm1)
        self.MOTORB = Motor(pina2, pinb2, pwm2)

    def set_speed(self, speed) :
        self.MOTORA.set_speed(speed)
        self.MOTORB.set_speed(speed)
        sleep(1)
        self.MOTORA.set_speed(0)
        self.MOTORB.set_speed(0)