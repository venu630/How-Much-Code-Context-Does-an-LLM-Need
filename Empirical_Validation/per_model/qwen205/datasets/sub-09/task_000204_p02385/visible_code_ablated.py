
import sys

def getKeyFromValue(dice, value):
    keys = [k for k, v in dice.items() if v == value]
    if keys:
        return keys[0]
    return None


def initDice(numbers):  
    dice = {'top': numbers[0], 'bottom': numbers[5], 'front': numbers[1],
            'back': numbers[4], 'right': numbers[2], 'left': numbers[3]}
    return dice


def rollDice(dice, direction):  
    if direction == 'N':
        top = dice['front']
        bottom = dice['back']
        front = dice['bottom']
        back = dice['top']
        dice['top'] = top
        dice['bottom'] = bottom
        dice['front'] = front
        dice['back'] = back
    elif direction == 'S':
        top = dice['back']
        bottom = dice['front']
        front = dice['top']
        back = dice['bottom']
        dice['top'] = top
        dice['bottom'] = bottom
        dice['front'] = front
        dice['back'] = back
    [MASK]
    return dice


def spinDice(dice):
    front = dice['right']
    right = dice['back']
    back = dice['left']
    left = dice['front']
    dice['front'] = front
    dice['right'] = right
    dice['back'] = back
    dice['left'] = left
    return dice

def assertDice(dice_1, dice_2):
    if dice_1 == dice_2:
        print('Yes')
        sys.exit()

def checkDice(dice_1,dice_2):
    assertDice(dice_1, dice_2)
    for i in range(3):
        dice_1 = spinDice(dice_1)
        assertDice(dice_1, dice_2)

numbers_1 = [int(i) for i in input().split()]
dice_1 = initDice(numbers_1)
numbers_2 = [int(i) for i in input().split()]
dice_2 = initDice(numbers_2)

checkDice(dice_1,dice_2)


roll_directions = [['N'], ['S'], ['W'],['E'],['N','N']]

dice_1 = initDice(numbers_1)

for direction in roll_directions:
    for d in direction:
        dice_1 = rollDice(dice_1, d)
    checkDice(dice_1,dice_2)
    dice_1 = initDice(numbers_1)






print('No')