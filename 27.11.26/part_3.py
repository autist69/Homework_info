"""
Использовал подсказки от ИИ, так как не выходило получить более-менее адекватный текст,
но даже так исходный текст получить не удалось. Текст расшифрованный "в лоб" с помощью ИИ:
"""

class Monoalphabet:
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    frequency_alphabet = "оеаинтсрвлкмдпуяыьгзбчйхжшюцщэфъё"

    def __init__(self, keytable={}):
        lower_code = {x : y for x, y in zip(self.alphabet, keytable)}
        upper_code = {x.upper() : y.upper() for x, y in zip(self.alphabet, keytable)}
        self.code = lower_code
        self.code.update(upper_code)
        self.decode = {y : x for x, y in self.code.items()}

    def encoding(self, text:str)->str:
        return "".join([self.code.get(char, char) for char in text])

    def decoding(self, line:str)->str:
        return ''.join([self.decode.get(char, char) for char in line])


from collections import Counter

alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

cipher_text = """Егпж Огнщющжэ (ацягэяпэогбюцы йэсщюэ)
Мэяхючысгс ажцмянщющгс егпжю ажщбцы йэсщюз иояищби сюцрэяпэогбюц егпжэ. Етэ Эях-Чюгмг о щюцгв жэьцвэв
ацчэйя, лбц цълюлзщ сюцрэяпэогбюц егпжэ мцюцяюх-бэчг ажцмянщ ацм мэфбш и лэьбюцй чжгабцюэягйг г ажцюзс
ажцмяця гцаяхйцюэьб сюцрэяпэогбюц егпжэ. О Щюцащ бэчгц егпжэ ьзяг оаьжюцъ цягшюэ о 1467 рцмт гбэяхюшчгс
эжвгбчбцчжс Яццю вэббгшбэ Эяхьцжг. О XVI ющц цющсёчгы ьэьб Гцрюю Бжгбцсгы о щюцы чюгрг “Шбцюцрэяпэог”
ажцмэюгя швцт ацягэяпэогбюц егпжюцюгг о югмц вэяёэз. Бяцця шяцюцъя оэжгюв м гцаяхйцюэюгс шсцэюцюь
япэюгоцю ьзя цягшюэ о 1563 рцмт Миэьэббгшбэ мяцяэ Ацмбе о щюц чюгрг “Ажц шчжэбтф йюэжгцчбх цбмяцхюэв чтю”.
Ацяцмщсгс шяцюцъ о хэёябгг ацягэяпэогбюз егпжю сцюцх швбэьх жцбцюэюс сэегюз, ажгшцюь цбцжяы сцюцх швбэьх
ющсёчтф сэегюг Enigma, хэёэьбцбюяо о 1917 р. Шбх ацягэяпэогбюз егпжю йэчэфлюцю о сюцрцхэюбюц ажгшцюцгг
хэёяюцвз егпжю ажцмянщющгс йэсщюз ч ажцмянщющюцюл лгяпт ояю егпжцсцб ажцмянщющюцб лцбэб. Бц шбх ь чэюмця ояючю ац
цбмяцхюэв чтюэ ацягэяпэогбюц гцяцюю г ацягэяпэогбюц йэсщюз."""

russian_freq = "оеаинтсрвлкмдпуяыьгзбчйхжшюцщэфъё"

letters = [char.lower() for char in cipher_text if char.lower() in alphabet]

counts = Counter(letters)
cipher_freq = "".join([char for char, count in counts.most_common()])
keytable = [""] * 33

for i in range(len(cipher_freq)):
    original_index = alphabet.index(cipher_freq[i])
    keytable[original_index] = russian_freq[i]

for i in range(33):
    if keytable[i] == "":
        keytable[i] = alphabet[i]

final_key = "".join(keytable)
print(f"Сгенерированный ключ: {final_key}\n")

decoder = Monoalphabet(final_key)
print("--- РАСШИФРОВАННЫЙ ТЕКСТ ---")
print(decoder.decoding(cipher_text))
