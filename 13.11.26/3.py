"""
Использовал ИИ для того, чтобы узнать, как перевести строку в нужные элементы.
"""

import re

def elements(line:str)->list:
    return re.findall(r"\d+\.?\d*|[+\-*/()]", line)

def priority(symb:str)->int:
    if symb in ["+", "-"]:
        return 1
    if symb in ["*", "/"]:
        return 2
    return 0

def to_postfix(elems:list, fl=False)->list:
    dock, out = [], []
    for symb in elems:
        if symb[0].isdigit():
            out.append(symb)
        elif symb == "(":
            dock.append(symb)
        elif symb == ")":
            while dock and dock[-1] != "(":
                out.append(dock.pop())
            if dock:
                dock.pop()
            else:
                print("Wrong function")
                break
        else:
            if fl:
                while (dock and dock[-1] != '(' and
                       priority(dock[-1]) > priority(symb)):
                    out.append(dock.pop())
                dock.append(symb)
            else:
                while (dock and dock[-1] != '(' and
                       priority(dock[-1]) >= priority(symb)):
                    out.append(dock.pop())
                dock.append(symb)

    while dock:
        out.append(dock.pop())

    return out

def to_prefix(elems:list)->list:
    elems = elems[::-1]
    for i in range(len(elems)):
        if elems[i] == "(":
            elems[i] = ")"
        elif elems[i] == ")":
            elems[i] = "("

    res = to_postfix(elems, fl=True)
    res = res[::-1]
    return res

line = str(input("Введите функцию (стандартные обозначения: +, -, *, /, ^): "))

elems = elements(line)

print("Обратная нотация:", *to_postfix(elems))
print("Прямая нотация:", *to_prefix(elems))
