import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?



    print('Welcome to the my humble abode, which may not seem very humble')
    print_dramatic_text('THE ARENA CALLS YOU...')
    name = input('Name: ')
    print('Now Give all your infromation')
    role = input('Role: ')

    print('Your name is ' + name + ' and your role is ' + role + '.')
    print_dramatic_text('Fight the Monsters ...')

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)
    if roll >= 3:
       print('you lose')
    elif roll <= 6:
        print('Slay Queen')
    input('Press Enter to roll a d20')
    roll = random.randint(1,20)
    draw_d20(roll)
    if roll <= 15:
        print_dramatic_text('K.O.')
    elif roll == 17: 
        print('You ate that')
    if roll <= 20:
        print('you win')
    