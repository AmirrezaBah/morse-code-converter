"""Interactive and command-line entry point."""

import argparse
import sys
from pathlib import Path
from morse_code import encode, decode, write_wav, morse_coder_decoder


def main(argv=None):
    parser = argparse.ArgumentParser(description='Encode and decode International Morse code.')
    commands = parser.add_subparsers(dest='command')
    for name in ('encode', 'decode', 'audio'):
        command = commands.add_parser(name)
        inputs = command.add_mutually_exclusive_group(required=True)
        inputs.add_argument('message', nargs='?', help='Message (quote multiple words).')
        inputs.add_argument('-i', '--input', type=Path, help='Read a UTF-8 text file.')
        if name == 'audio':
            command.add_argument('-o', '--output', type=Path, required=True, help='New WAV file.')
            command.add_argument('--wpm', type=int, default=20)
            command.add_argument('--frequency', type=int, default=600)
            command.add_argument('--morse', action='store_true', help='Input is already Morse.')
        else:
            command.add_argument('-o', '--output', type=Path, help='Write a new UTF-8 text file.')
    args = parser.parse_args(argv)
    if args.command is None:
        morse_coder_decoder()
        return 0
    try:
        message = args.input.read_text(encoding='utf-8-sig') if args.input else args.message
        if args.command == 'audio':
            if args.output.suffix.lower() != '.wav':
                raise ValueError('Audio output must end in .wav.')
            code = message
            code = code if args.morse else encode(code)
            # Refuse to overwrite any existing file, including the input file.
            if args.output.exists() or args.output.is_symlink():
                raise FileExistsError(f'Output already exists: {args.output}')
            write_wav(code, args.output, args.wpm, args.frequency)
            print(f'Audio saved to {args.output}')
        else:
            result = encode(message) if args.command == 'encode' else decode(message)
            if args.output:
                with args.output.open('x', encoding='utf-8') as output:
                    output.write(result + '\n')
                print(f'Result saved to {args.output}')
            else:
                print(result)
    except (ValueError, OSError, UnicodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
