"""International Morse code conversion and standard-timing WAV export."""

import math
import wave
from array import array
import sys

# A–Z, digits and common International Morse punctuation.
MORSE = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', (
    '.-', '-...', '-.-.', '-..', '.', '..-.', '--.', '....', '..', '.---',
    '-.-', '.-..', '--', '-.', '---', '.--.', '--.-', '.-.', '...', '-',
    '..-', '...-', '.--', '-..-', '-.--', '--..', '-----', '.----', '..---',
    '...--', '....-', '.....', '-....', '--...', '---..', '----.',
)))
MORSE.update({'.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
              '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
              '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
              '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
              '$': '...-..-', '@': '.--.-.'})
REVERSE = {code: char for char, code in MORSE.items()}


def encode(text):
    """Encode text; spaces separate letters and / separates words."""
    words = text.split()
    if not words:
        raise ValueError('Enter a non-empty message.')
    unsupported = sorted({char for word in words for char in word
                          if not char.isascii() or char.upper() not in MORSE})
    if unsupported:
        raise ValueError('Unsupported characters: ' + ', '.join(map(repr, unsupported)))
    return ' / '.join(' '.join(MORSE[char.upper()] for char in word) for word in words)


def decode(code):
    """Decode Morse using whitespace between letters and / between words."""
    words = code.strip().split('/')
    if not code.strip() or any(not word.strip() for word in words):
        raise ValueError('Enter Morse with non-empty words separated by /.')
    tokens = [word.split() for word in words]
    unknown = sorted({token for word in tokens for token in word if token not in REVERSE})
    if unknown:
        raise ValueError('Unknown Morse symbols: ' + ', '.join(map(repr, unknown)))
    return ' '.join(''.join(REVERSE[token] for token in word) for word in tokens)


def timing_units(code):
    """Return (tone_on, units) pairs: dots 1, dashes 3, gaps 1/3/7."""
    decode(code)  # Reject malformed input before generating audio.
    words = [word.split() for word in code.split('/')]
    events = []
    for wi, word in enumerate(words):
        if wi:
            events.append((False, 7))
        for li, letter in enumerate(word):
            if li:
                events.append((False, 3))
            for si, symbol in enumerate(letter):
                if si:
                    events.append((False, 1))
                events.append((True, 1 if symbol == '.' else 3))
    return events


def write_wav(code, path, wpm=20, frequency=600, sample_rate=22050):
    """Write mono 16-bit PCM Morse audio, with speed in PARIS words/minute."""
    if not 5 <= wpm <= 60:
        raise ValueError('Speed must be between 5 and 60 WPM.')
    if not 200 <= frequency <= 2000:
        raise ValueError('Frequency must be between 200 and 2000 Hz.')
    if sample_rate != 22050:
        raise ValueError('Sample rate must be 22050 Hz.')
    events = timing_units(code)
    unit = round(sample_rate * 1.2 / wpm)
    if sum(length for _, length in events) * unit > sample_rate * 600:
        raise ValueError('Audio exceeds the 10-minute limit.')
    # Cache the two tone lengths; short fades reduce clicks.
    tones = {}
    for length in (1, 3):
        n = length * unit
        fade = max(1, min(round(sample_rate * 0.005), n // 2))
        samples = array('h', (round(12000 * math.sin(2 * math.pi * frequency * i / sample_rate)
                                    * min(1, i / fade, (n - 1 - i) / fade)) for i in range(n)))
        if sys.byteorder != 'little':
            samples.byteswap()
        tones[length] = samples.tobytes()
    with open(path, 'xb') as output, wave.open(output, 'wb') as audio:
        audio.setparams((1, 2, sample_rate, 0, 'NONE', 'not compressed'))
        for on, length in events:
            audio.writeframesraw(tones[length] if on else b'\x00\x00' * (unit * length))


def morse_coder_decoder():
    """Keep the original interactive workflow without recursive calls."""
    print('Morse Code Converter — C: encode, D: decode, Q: quit')
    while True:
        try:
            choice = input('\nChoose C, D or Q: ').strip().upper()
            if choice == 'Q':
                return
            if choice not in ('C', 'D'):
                print('Choose C, D or Q.')
                continue
            message = input('Message: ')
            print(encode(message) if choice == 'C' else decode(message))
        except ValueError as error:
            print(f'Error: {error}')
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye!')
            return
