
grammar = {}

n = int(input("Enter number of productions: "))

for i in range(n):
    rule = input("Enter production: ")
    left, right = rule.split("=")
    grammar[left] = right.split("|")

first = {nt: set() for nt in grammar}
follow = {nt: set() for nt in grammar}

def find_first(symbols):
    result = set()

    for ch in symbols:
        if ch == '#':
            result.add('#')
            break

        elif ch.isupper():
            result.update(first[ch] - {'#'})

            if '#' not in first[ch]:
                break
        else:
            result.add(ch)
            break
    else:
        result.add('#')

    return result

change = True

while change:
    change = False

    for nt in grammar:
        for prod in grammar[nt]:
            old = len(first[nt])
            first[nt].update(find_first(prod))

            if len(first[nt]) != old:
                change = True


# Start symbol gets $
start = list(grammar.keys())[0]
follow[start].add('$')

# Calculate FOLLOW sets
change = True

while change:
    change = False

    for nt in grammar:
        for prod in grammar[nt]:
            for i in range(len(prod)):
                if prod[i].isupper():
                    old = len(follow[prod[i]])

                    next_part = prod[i+1:]

                    if next_part:
                        temp = find_first(next_part)
                        follow[prod[i]].update(temp - {'#'})

                        if '#' in temp:
                            follow[prod[i]].update(follow[nt])
                    else:
                        follow[prod[i]].update(follow[nt])

                    if len(follow[prod[i]]) != old:
                        change = True


# Display result
print("\nFIRST Sets:")

for nt in grammar:
    print("FIRST(", nt, ") =", sorted(first[nt]))

print("\nFOLLOW Sets:")

for nt in grammar:
    print("FOLLOW(", nt, ") =", sorted(follow[nt]))
