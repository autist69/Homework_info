import re

def elements(line:str)->list:
    return re.findall(r"\d+\.?\d*|[+\-*/()]", line)

def calculating(line:str)->float:
    elems = elements(line)
    dock = []
    if not elems:
        print("Empty function!")
        return
    
    for elem in elems:
        if elem in ["+", "-", "*", "/"]:
            if len(dock) < 2:
                print("Wrong function!")
                return

            second = dock.pop()
            first = dock.pop()

            if elem == "+":
                dock.append(first + second)
            elif elem == "-":
                dock.append(first - second)
            elif elem == "*":
                dock.append(first * second)
            elif elem == "/":
                if second == 0:
                    print("Impossible operation!")
                    return
                dock.append(first / second)
        else:
            try:
                dock.append(float(elem))
            except:
                print("Wrong symbol!")
                return

    if len(dock) == 1:
        return dock[0]
    else:
        print("Wrong function!")
        return

line = str(input("Введите функцию (поддерживаемые операции: +, -, *, /): "))
print(f"Результат: {calculating(line)}")
