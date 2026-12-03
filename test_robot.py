from time import sleep
from utils.robot import Robot

PINA1 = "5"
PINB1 = "6"
PWM1 = "13"

PINA2 = "14"
PINB2 = "15"
PWM2 = "18"


def main():
    print("Initialisation du robot...")
    robot = Robot(PINA1, PINB1, PWM1, PINA2, PINB2, PWM2)

    try:
        print("Test 1 : Avancer à vitesse moyenne (150)")
        robot.set_speed(150)
        sleep(1)

        print("Test 2 : Avancer à pleine vitesse (255)")
        robot.set_speed(255)
        sleep(1)

        print("Test 3 : Reculer à vitesse moyenne (-150)")
        robot.set_speed(-150)
        sleep(1)

        print("Test 4 : Reculer à pleine vitesse (-255)")
        robot.set_speed(-255)
        sleep(1)

        print("Test 5 : Arrêt (0)")
        robot.set_speed(0)
        print("Tests terminés.")

    except KeyboardInterrupt:
        print("\nArrêt d'urgence demandé.")
        robot.set_speed(0)


if __name__ == "__main__":
    main()
