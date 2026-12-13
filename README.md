# Morse Code Converter

A dependency-free Python utility for bidirectional International Morse code conversion, text-file processing, and audible Morse signal generation in WAV format. It preserves the original interactive console interface while providing command-line commands for repeatable use.

## Features

- Encode ASCII letters, digits and 18 common punctuation characters.
- Decode Morse symbols into uppercase text.
- Normalize whitespace and validate unsupported characters and malformed codes.
- Read UTF-8 input files and optionally save conversion results to new text files.
- Generate mono PCM WAV signals with configurable speed and tone frequency.
- Prevent accidental overwriting of existing output files.
- Run automated regression tests using the Python standard library.

## Getting started

Python 3.10 or later is recommended. No third-party dependencies are required.

```bash
git clone https://github.com/AmirrezaBah/morse-code-converter.git
cd morse-code-converter
python main.py
```

Choose C to encode, D to decode, or Q to quit. The interactive menu uses a loop rather than recursion.

## Command-line usage

```bash
python main.py encode "Hello, world!"
python main.py decode "... --- ..."
python main.py encode -i message.txt -o encoded.txt
python main.py decode -i encoded.txt -o decoded.txt
python main.py audio "SOS" -o sos.wav
python main.py audio "... --- ..." --morse --wpm 15 --frequency 700 -o signal.wav
python main.py --help
```

For file-based audio conversion, use `audio -i message.txt -o signal.wav` (add `--morse` if the file already contains Morse code). Quote messages containing spaces or shell-sensitive characters. Existing output files are not overwritten. Use a new filename.

## Conversion conventions

- A single space separates encoded letters; a slash separates words.
- Decoding accepts whitespace between symbols and optional spaces around word-separator slashes.
- Encoding is case-insensitive, and decoding produces uppercase text.
- Multiple spaces, tabs and line breaks in plaintext are normalized to a single word separator.
- A literal slash in plaintext is encoded as `-..-.`; the unencoded slash in Morse is a word separator.
- Unsupported characters (including accented letters) and invalid Morse tokens produce errors rather than silent data loss.

Example:

```text
Input:  SOS 123
Morse:  ... --- ... / .---- ..--- ...--
Decoded: SOS 123
```

## Audio timing

The audio exporter uses a 22,050 Hz mono, 16-bit PCM WAV file and the conventional Morse timing ratios:

| Event | Duration in units |
| --- | ---: |
| Dot | 1 |
| Dash | 3 |
| Gap between elements of a character | 1 |
| Gap between characters | 3 |
| Gap between words | 7 |

The dot duration is approximately 1.2 / WPM seconds (PARIS convention). The default speed is 20 WPM and the default tone frequency is 600 Hz. Supported ranges are 5–60 WPM and 200–2,000 Hz; output is limited to ten minutes. Short amplitude fades reduce clicks.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Interactive entry point, argument parsing and file conversion |
| `morse_code.py` | Symbol mapping, conversion, validation and WAV synthesis |
| `test_morse_code.py` | Standard-library regression tests |

## Testing

```bash
python -m unittest -v
```

Nine test methods cover known messages, round trips, punctuation, whitespace, invalid input, timing ratios, WAV structure and overwrite protection, file conversion, and long interactive sessions.

## Limitations

This educational converter supports A–Z, 0–9 and common punctuation, not every international extension or procedural signal. Capitalization and exact whitespace cannot be reconstructed after encoding. Audio export generates a signal from text or Morse symbols; it does not recognize Morse from recorded audio. WAV timing and file structure are tested programmatically, not by listening on every platform.

## Author

Amirreza Bahmani
