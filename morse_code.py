morse_dictionary = {".-": "A",
          "-...": "B",
          "-.-.": "C",
          "-..": "D",
          ".": "E",
          "..-.": "F",
          "--.": "G",
          "....": "H",
          "..": "I",
          ".---": "J",
          "-.-": "K",
          ".-..": "L",
          "--": "M",
          "-.": "N",
          "---": "O",
          ".--.": "P",
          "--.-": "Q",
          ".-.": "R",
          "...": "S",
          "-": "T",
          "..-": "U",
          "...-": "V",
          ".--": "W",
          "-..-": "X",
          "-.--": "Y",
          "--..": "Z",
          "-----": "0",
          ".----": "1",
          "..---": "2",
          "...--": "3",
          "....-": "4",
          ".....": "5",
          "-....": "6",
          "--...": "7",
          "---..": "8",
          "----.": "9",
          "/": ' '}



def morse_coder_decoder():
    request = input("Welcome to Simple Text to Morse Code Converter😊\n"
                    "Please Enter C if You Wish to Encode a Message,"
                    " D if You Wish to Decode a Message"
                    " And Any Other Key to Terminate the Program: ").upper()
    if request == 'C':
        reversed_morse_dictionary = {key: value for value, key in morse_dictionary.items()}
        message = input("Please Enter the Message that You Wish Morse-Coded: ").upper()
        proces_continue = char_finder_translator(msg=message, dictionary=reversed_morse_dictionary, mtd='encode')
        if proces_continue[0]:
            return print(f"Encoding Complete\n"
                         f"Original Message: {message}\n"
                         f"Morse Coded: {proces_continue[1]}"), morse_coder_decoder()
        else:
            return print(f'Character(s) {proces_continue[1]} Not Found in the Dictionary.\n'
                         f'Reloading'), morse_coder_decoder()
    elif request == 'D':
        message = input("Please Enter the Message that You Wish Decoded: ").split()
        proces_continue = char_finder_translator(msg=message, dictionary=morse_dictionary, mtd='decode')
        if proces_continue[0]:
            return print(f'Message Decoded.\n'
                         f'Original Message: {message}\n'
                         f'Decoded Message: {proces_continue[1]}'), morse_coder_decoder()
        else:
            return print(f'Character(s) {proces_continue[1]} Not Found in the Dictionary.\n'
                         f'Reloading'), morse_coder_decoder()

    else:
        return print("Have a Nice Day!")

def char_finder_translator(msg, dictionary, mtd):
    new_msg = ''
    not_found_chars = []
    for char in msg:
        if char in dictionary:
            if mtd == 'encode':
                new_msg += (dictionary[char] + ' ')
            elif mtd == 'decode':
                new_msg += dictionary[char]
        else:
            not_found_chars.append(char)
    if not not_found_chars:
        return True, new_msg
    else:
        return False, not_found_chars