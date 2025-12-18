print("Welcome to your very own morse code converter")
original_word = input("Type in the word you want to convert: ").upper()
morse_code = {
    'A': '.-', 
    'B': '-...',
    'C': '-.-.',
    'D': '-..',
    'E': '.',
    'F': '..-.',
    'G': '--.',
    'H': '....',
    'I': '..',
    'J': '.---',
    'K': '-.-',
    'L': '.-..',
    'M': '--',
    'N': '-.',
    'O': '---',
    'P': '.--.',
    'Q': '--.-',
    'R': '.-.',
    'S': '...',
    'T': '-',
    'U': '..-',
    'V': '...-',
    'W': '.--',
    'X': '-..-',
    'Y': '-.--',
    'Z': '--..'
}

morse_word = ""
for letter in original_word:
    if letter in morse_code:
        morse_word += morse_code[letter] + " "
print(morse_word)

