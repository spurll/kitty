#!/usr/bin/env python3

# Written by Gem and Huxley Newman. Licensed under the MPL2 License.


from random import randint


CAT = r"""    /\      /\
   /  \____/  \
  |            |
 =|   0    0   |=
==|            |==
 =|    \/\/    |=
  |____________|
"""

LOVE = r"""    /\      /\
   /  \____/  \
  |            |
 =|   ^    ^   |=
==|            |==
 =|    \__/    |=
  |____________|
"""

HATE = r"""    /\      /\
   /  \____/  \
  |            |
 ~|   \    /   |~
~~|            |~~
 ~|    /\/\    |~
  |____________|
"""

RESULTS = [
    ['Kitty thought the {food} was pretty good.', LOVE],
    ['Kitty enjoyed the {food}.', LOVE],
    ['Kitty liked the {food}.', LOVE],
    ['Kitty really liked the {food}.', LOVE],
    ["Kitty didn't like the {food}.", HATE],
    ['Kitty hated the {food}.', HATE],
    ['Kitty despised the {food}.',  HATE],
    ['Kitty thought the {food} was weird.', HATE],
    ['Kitty thought the {food} was delicious.', LOVE],
    ["Kitty wasn't really interested in the {food}.", HATE],
    ['Kitty decided to save the {food} for later.', HATE],
    ['Kitty is going to re-gift the {food}.', HATE],
    ['Kitty was hoping for something other than {food}.', HATE],
    ['Kitty yeeted the {food} across the room.', HATE]
]

WIN = [
    'baigan bharta',
    'cat food'
]

prefs = {}


def main():
    print(CAT)
    done = False
    while not done:
        print("What would you like to feed the kitty?")
        food = input(">> ")
        done = evaluate(food)


def evaluate(food):
    if not food:
        print('Kitty has lost interest in you. Goodbye.')
        return True

    if food in WIN:
        print("You found kitty's favourite food! You win!")
        return True

    # If food not encountered before, create a preference
    if food not in prefs:
        prefs[food] = randint(0, len(RESULTS) - 1)

    print(RESULTS[prefs[food]][0].format(food=food))
    print
    print(RESULTS[prefs[food]][1])
    return False


if __name__ == '__main__':
    main()
