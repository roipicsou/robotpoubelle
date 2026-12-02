from gpiozero import DigitalOutputDevice, PWMOutputDevice

class Motor :
    def __init__(self, pinA, pinB, pwm):
        self.PINA = DigitalOutputDevice(pinA)
        self.PINB = DigitalOutputDevice(pinB)
        self.PWM = PWMOutputDevice(pwm)

    def set_speed(self, speed) :
        contraine_speed = min(max(speed, -255), 255)

        if(contraine_speed > 0) :
            self.PINA.on()
            self.PINB.off()
        elif(contraine_speed < 0) :
            self.PINA.off()
            self.PINB.on()
        else :
            self.PINA.off()
            self.PINB.off()

        pourcentage =  (abs(contraine_speed) / abs(255)) * 100
        self.PWM.value = pourcentage