
rules = {
    1: ('S', 2),
    2: ('A', 1)
}

action = {
    (0, 'a'): 's2',
    (2, 'b'): 's4',
    (1, '$'): 'accept',
    (3, '$'): 'r1',
    (4, '$'): 'r2'
}

goto = {
    (0, 'S'): 1,
    (2, 'A'): 3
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
