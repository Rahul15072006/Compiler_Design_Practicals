
def priority(op):
    if op == '+':
        return 1
    elif op == '*':
        return 2
    return 0


def check(exp):
    exp = exp.replace(" ", "")

    if not exp:
        return False

    parts = re.findall(r'[a-zA-Z_]\w*|[+*()]', exp)

    if ''.join(parts) != exp:
        return False

    stack = []
    need_var = True

    for item in parts:

        if item[0].isalpha() or item[0] == '_':
            if not need_var:
                return False
            need_var = False

        elif item == '(':
            if not need_var:
                return False
            stack.append(item)

        elif item == ')':
            if need_var or not stack:
                return False
            stack.pop()

        elif item in ['+', '*']:
            if need_var:
                return False
            need_var = True

    return not need_var and not stack


import re

exp = input("Enter an expression: ")

if check(exp):
    print("Expression Accepted")
else:
    print("Expression Rejected")
