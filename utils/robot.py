from .motor import Motor

class Robot :
    """
    La class du robot
    
    Elle peremt de controler un robot qui utiliser un rasbery pi 3

    Attributes
    ----------
    pina1 : PIN
        Pin de controle a du moteur gauche
    pinb1 : PIN
        Pin de contole b du moteur gauche
    pwm1 : PIN
        Pin PWM du moteur gauche
    pina2 : PIN
            Pin de controle a du moteur droit
    pinb2 : PIN
        Pin de contole b du moteur droit
    pwm2 : PIN
        Pin PWM du moteur droit

    Methods
    -------
    set_speed(speed)
        Permet de donner au robot une vitesse
    """

    def __init__(self, pina1, pinb1, pwm1, pina2, pinb2, pwm2):
        """
        Parameters
        ----------
        pina1 : PIN
            Pin de controle a du moteur gauche
        pinb1 : PIN
            Pin de contole b du moteur gauche
        pwm1 : PIN
            Pin PWM du moteur gauche
        pina2 : PIN
            Pin de controle a du moteur droit
        pinb2 : PIN
            Pin de contole b du moteur droit
        pwm2 : PIN
            Pin PWM du moteur droit
        """
        self.MOTORA = Motor(pina1, pinb1, pwm1)
        self.MOTORB = Motor(pina2, pinb2, pwm2)

    def set_speed(self, speed) :
        """
        Donner un vitesse au moteur du robot

        Parameters
        ----------
        speed : int
            la vitesse des moteur
        """
        self.MOTORA.set_speed(speed)
        self.MOTORB.set_speed(speed)
