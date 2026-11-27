
rules = {
    3: ('S', 2),
    4: ('A', 1)
}

action = {
    (0, 'a'): 's2',
    (2, 'b'): 's4',
    (1, '$'): 'accept'
}

goto = {
    (0, 'S'): 1,
    (2, 'A'): 3
}

word = input("Enter a string: ") + '$'

state = [0]
symbol = []
i = 0

while True:

    current = word[i]
    step = state[-1]

    if (step, current) in action:

        move = action[(step, current)]

        if move == 'accept':
            print("String Accepted")
            break

        elif move[0] == 's':
            symbol.append(current)
            state.append(int(move[1:]))
            i += 1

    elif step in rules:

        left, count = rules[step]

        for j in range(count):
            symbol.pop()
            state.pop()

        symbol.append(left)
        state.append(goto[(state[-1], left)])

    else:
        print("String Rejected")
        break
