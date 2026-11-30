"""
Методом тыка: key = 19
"""

class Caesar:
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

    def __init__(self, key:int):
        self.code = dict()
        self.decode = dict()
        l = len(self.alphabet)

        for i in range(l):
            self.code[self.alphabet[i]] = self.alphabet[(i + key) % l]
            self.code[self.alphabet[i].upper()] = self.alphabet[(i + key) % l].upper()
            self.decode[self.alphabet[i]] = self.alphabet[(i - key) % l]
            self.decode[self.alphabet[i].upper()] = self.alphabet[(i - key) % l].upper()

    def encoding(self, text:str)->str:
        return "".join([self.code.get(char, char) for char in text])

    def decoding(self, text:str)->str:
        return "".join([self.decode.get(char, char) for char in text])

text, line = "", ""
while line != ".":
    line = input()
    text = text + "\n" + line


for i in range(19, 20):
    new_text = Caesar(i)
    print(new_text.decoding(text))
