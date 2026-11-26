
import re

key_list = ["int", "float", "if", "else", "while", "return"]

op_list = ["+", "-", "*", "/", "=", ">", "<"]

source_line = input("Enter a statement: ")

word_list = re.findall(
    r'[a-zA-Z_]\w*|\d+|[+\-*/=<>]|[(){};,]',
    source_line
)

print("\nLexical Analysis Result:")

for item in word_list:

    if item in key_list:
        print(item, " : Keyword")

    elif item in op_list:
        print(item, " : Operator")

    elif item.isdigit():
        print(item, " : Number")

    elif item[0].isalpha() or item[0] == "_":
        print(item, " : Identifier")

    else:
        print(item, " : Special Symbol")
