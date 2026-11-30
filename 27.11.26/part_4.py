class Vigenere:
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

    def __init__(self, keyword):
        self.alphaindex = {ch : index for index, ch in enumerate(self.alphabet)}
        self.key = [self.alphaindex[letter] for letter in keyword.lower()]

    def caesar(self, letter, shift, fl):
        if fl:
            if letter in self.alphaindex:
                index = (self.alphaindex[letter] + shift)%len(self.alphabet)
                cipherletter = self.alphabet[index]
            elif letter.lower() in self.alphaindex:
                cipherletter = self.caesar(letter.lower(), shift, 1).upper()
            else:
                cipherletter = letter
        else:
            if letter in self.alphaindex:
                index = (2 * self.alphaindex[letter] - shift)%len(self.alphabet)
                cipherletter = self.alphabet[index]
            elif letter.lower() in self.alphaindex:
                cipherletter = self.caesar(letter.lower(), shift, 0).upper()
            else:
                cipherletter = letter
        return cipherletter

    def encode(self, line):
        ciphertext = []
        for i, letter in enumerate(line):
            shift = self.key[i % len(self.key)]
            cipherletter = self.caesar(letter, shift, 1)
            ciphertext.append(cipherletter)

        return ''.join(ciphertext)

    def decode(self, line):
        ciphertext = []
        for i, letter in enumerate(line):
            shift = self.key[i % len(self.key)]
            cipherletter = self.caesar(letter, shift, 0)
            ciphertext.append(cipherletter)
        
        return ''.join(ciphertext)


keyword = input('keyword=')
cipher = Vigenere(keyword)

line = input()
while line != '.':
    print(cipher.decode(line))
    line = input()
