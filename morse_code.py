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
        encoded_message = ''
        not_found_chars = []
        for character in message:
            if character in reversed_morse_dictionary:
                encoded_message += (reversed_morse_dictionary[character] + ' ')
            else:
                not_found_chars.append(character)
        if not not_found_chars:
            return print(f"Encoding Complete\n"
                         f"Original Message: {message}\n"
                         f"Morse Coded: {encoded_message}"), morse_coder_decoder()
        else:
            return print(f'Character(s) {not_found_chars} Not Found in the Dictionary.\n'
                         f'Reloading'), morse_coder_decoder()
    elif request == 'D':
        message = input("Please Enter the Message that You Wish Decoded: ").split()
        decoded_message = ''
        not_found_chars = []
        for character in message:
            if character in morse_dictionary:
                decoded_message += morse_dictionary[character]
            else:
                not_found_chars.append(character)
        if not not_found_chars:
            return print(f'Message Decoded.\n'
                         f'Original Message: {message}\n'
                         f'Decoded Message: {decoded_message}'), morse_coder_decoder()
        else:
            return print(f'Character(s) {not_found_chars} Not Found in the Dictionary.\n'
                         f'Reloading'), morse_coder_decoder()

    else:
        return print("Have a Nice Day!")
