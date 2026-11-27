
grammar = {
    'E': ['aA'],
    'A': ['bA', '#']
}

table = {
    ('E', 'a'): 'aA',
    ('A', 'b'): 'bA',
    ('A', '$'): '#'
}

stack = ['$', 'E']

string = input("Enter input string: ") + '$'

i = 0

while stack:
    top = stack.pop()
    current = string[i]

    if top == '$' and current == '$':
        print("String Accepted")
        break

    elif top == current:
        i += 1

    elif top in grammar:
        if (top, current) in table:
            production = table[(top, current)]

            if production != '#':
                for symbol in reversed(production):
                    stack.append(symbol)
        else:
            print("String Rejected")
            break

    else:
        print("String Rejected")
        break
