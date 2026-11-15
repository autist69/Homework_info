"""
Спросил у ИИ, как сделать рекурсивный спуск для построения дерева.
"""

import re

class tree:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def elements(line:str)->list:
    return re.findall(r"\d+\.?\d*|[+\-*/()]", line)

def make_tree(elems:list)->tree:
    ind = 0
    l = len(elems)

    def functions_1()->tree:
        nonlocal ind
        node = functions_2()
        while ind < l and elems[ind] in ["+", "-"]:
            func = elems[ind]
            ind += 1
            right = functions_2()
            node = tree(func, node, right)
        return node

    def functions_2()->tree:
        nonlocal ind
        node = numbers_hooks()
        while ind < l and elems[ind] in ["*", "/"]:
            func = elems[ind]
            ind += 1
            right = numbers_hooks()
            node = tree(func, node, right)
        return node

    def numbers_hooks()->tree:
        nonlocal ind
        if elems[ind] == "(":
            ind += 1
            node = functions_1()
            if ind < l and elems[ind] == ")":
                ind += 1
            else:
                print("Wrong function!")
            return node
        else:
            node = tree(elems[ind])
            ind += 1
            return node

    return functions_1()

def prefix(node:tree)->str:
    if not node.left and not node.right:
        return node.value
    return f"{node.value} {prefix(node.left)} {prefix(node.right)}"

def postfix(node:tree)->str:
    if not node.left and not node.right:
        return node.value
    return f"{postfix(node.left)} {postfix(node.right)} {node.value}"

def result(line:str)->tree:
    elems = elements(line)
    res = make_tree(elems)

    print(f"Прямая нотация: {prefix(res)}")
    print(f"Обратная нотация: {postfix(res)}")

    return res

line = str(input("Напишите функцию (стандартные обозначения: +, -, *, /): "))
res = result(line)
