from gpiozero import DigitalOutputDevice, PWMOutputDevice

class Motor :
    """
    La class du moteur
        
    Elle peremt de controler un moteur
    
    Attributes
    ----------
    pina : PIN
        Pin de controle a du moteur
    pinb : PIN
        Pin de contole b du moteur
    pwm : PIN
        Pin PWM du moteur
    
    Methods
    -------
    set_speed(speed)
        Permet de donner au moteur une vitesse
    """
    def __init__(self, pinA, pinB, pwm):
        """
        Parameters
        ----------
        pina : PIN
            Pin de controle a du moteur gauche
        pinb : PIN
            Pin de contole b du moteur gauche
        pwm : PIN
            Pin PWM du moteur gauche
        """
        self.PINA = DigitalOutputDevice(pinA)
        self.PINB = DigitalOutputDevice(pinB)
        self.PWM = PWMOutputDevice(pwm)

    def set_speed(self, speed) :
        """
        Donner un vitesse au moteur
        
        Parameters
        ----------
        speed : int
            la vitesse des moteur
        """
        contraine_speed = min(max(speed, -255), 255)
        print(contraine_speed)

        if(contraine_speed > 0) :
            self.PINA.on()
            self.PINB.off()
            print("En avent")
        elif(contraine_speed < 0) :
            self.PINA.off()
            self.PINB.on()
            print("En arriere")
        else :
            self.PINA.off()
            self.PINB.off()
            print("Stop")

        pourcentage =  max(0.0, min(1.0, speed / 255.0))
        self.PWM.value = pourcentage