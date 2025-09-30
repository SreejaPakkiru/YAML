import random, yaml
import getpass

with open("game_config.yaml","r") as f:
    config = yaml.safe_load(f)

range_min = config['range']['min']
range_max= config['range']['max']
guesses_allowed = config['guesses']

mode = config['mode']

if mode == "single":
    correct_number = random.randint(range_min, range_max)

elif mode == "multi":
    correct_number = int(getpass("Player 2, please enter number to guess: "))

else:
    print("Invalid Comfig")
    exit()

for i in range(guesses_allowed):
    
    guess = int(input("Enter guess: "))

    if guess == correct_number:
        print(f"Correct! you needed {i+1} tries")
        solved = True
        break
    elif guess < correct_number:
        print("too low")
    else:
        print("Too high")

if not solved:
    print("you lost. The number was", correct_number)

