
rules = {
    1: ('S', 2),
    2: ('C', 2),
    3: ('C', 1)
}

action = {
    (0, 'c'): 's3',
    (0, 'd'): 's4',
    (1, '$'): 'accept',
    (2, 'c'): 's3',
    (2, 'd'): 's4',
    (3, 'c'): 's3',
    (3, 'd'): 's4',
    (4, 'c'): 'r3',
    (4, 'd'): 'r3',
    (4, '$'): 'r3',
    (5, '$'): 'r1',
    (6, 'c'): 'r2',
    (6, 'd'): 'r2',
    (6, '$'): 'r2'
}

goto = {
    (0, 'S'): 1,
    (0, 'C'): 2,
    (2, 'C'): 5,
    (3, 'C'): 6
}

word = input("Enter a string: ") + '$'

state = [0]
i = 0

while True:

    current = word[i]
    step = state[-1]

    if (step, current) not in action:
        print("String Rejected")
        break

    move = action[(step, current)]

    if move == 'accept':
        print("String Accepted")
        break

    elif move[0] == 's':
        state.append(int(move[1:]))
        i += 1

    else:
        number = int(move[1:])
        left, count = rules[number]

        for j in range(count):
            state.pop()

        new_state = goto[(state[-1], left)]
        state.append(new_state)
