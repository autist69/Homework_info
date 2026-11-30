class Atbash:
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

    def __init__(self):
        lower_code = {x : y for x, y in zip(self.alphabet, self.alphabet[::-1])}
        upper_code = {x.upper() : y.upper() for x, y in zip(self.alphabet, self.alphabet[::-1])}
        self.code = lower_code
        self.code.update(upper_code)

    def encode(self, text:str)->str:
        return "".join([self.code.get(char, char) for char in text])

new_text = Atbash()
text = input()

while text != '.':
    print(new_text.encode(text))
    text = input()
