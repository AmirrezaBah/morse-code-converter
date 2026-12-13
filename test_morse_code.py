import contextlib
import io
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from main import main
from morse_code import MORSE, decode, encode, timing_units, write_wav, morse_coder_decoder


class MorseTests(unittest.TestCase):
    def test_sos(self):
        self.assertEqual(encode('SOS'), '... --- ...')
        self.assertEqual(decode('... --- ...'), 'SOS')

    def test_round_trip(self):
        text = ' '.join(MORSE)
        self.assertEqual(decode(encode(text)), text)
        self.assertEqual(decode(encode('Hello, world! 123')), 'HELLO, WORLD! 123')

    def test_whitespace_and_slash(self):
        self.assertEqual(encode(' A\tB\nC '), '.- / -... / -.-.')
        self.assertEqual(decode('.-/-... / -.-.'), 'A B C')
        self.assertEqual(decode(encode('A/B')), 'A/B')

    def test_invalid_input(self):
        for text in ('', '  ', 'café', '🙂', 'ß'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                encode(text)
        for code in ('', '......', 'abc', '/ .-', '.- // -...', '.- /'):
            with self.subTest(code=code), self.assertRaises(ValueError):
                decode(code)

    def test_timing(self):
        self.assertEqual(timing_units('.- / -'), [(True, 1), (False, 1), (True, 3), (False, 7), (True, 3)])
        self.assertEqual(timing_units('. -'), [(True, 1), (False, 3), (True, 3)])

    def test_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'sos.wav'
            write_wav('... --- ...', path)
            with wave.open(str(path), 'rb') as audio:
                self.assertEqual(audio.getnchannels(), 1)
                self.assertEqual(audio.getsampwidth(), 2)
                self.assertEqual(audio.getframerate(), 22050)
                self.assertEqual(audio.getnframes(), 27 * 1323)
                self.assertNotEqual(audio.readframes(1323), bytes(2646))
            original = path.read_bytes()
            with self.assertRaises(FileExistsError):
                write_wav('.', path)
            self.assertEqual(path.read_bytes(), original)

    def test_audio_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'invalid.wav'
            for kwargs in ({'wpm': 0}, {'frequency': 3000}):
                with self.assertRaises(ValueError):
                    write_wav('.', path, **kwargs)
            with self.assertRaises(ValueError):
                write_wav(encode('T' * 2000), path, wpm=5)
            self.assertFalse(path.exists())

    def test_cli_files_and_overwrite(self):
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            source = Path(directory) / 'message.txt'
            output = Path(directory) / 'code.txt'
            source.write_text('SOS', encoding='utf-8')
            self.assertEqual(main(['encode', '-i', str(source), '-o', str(output)]), 0)
            self.assertEqual(output.read_text().strip(), '... --- ...')
            self.assertEqual(main(['decode', '-i', str(output), '-o', str(source)]), 1)
            self.assertEqual(source.read_text(), 'SOS')
            self.assertEqual(main(['encode', 'é']), 1)

    def test_interactive_menu(self):
        values = ['C', 'SOS'] * 1100 + ['Q']
        with patch('builtins.input', side_effect=values), contextlib.redirect_stdout(io.StringIO()):
            morse_coder_decoder()


if __name__ == '__main__':
    unittest.main()
