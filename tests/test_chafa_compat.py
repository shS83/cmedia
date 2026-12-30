"""Run with PYTHONPATH=src python3 -m unittest discover -s tests."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cmedia import app


class ChafaCompatibility(unittest.TestCase):
    def setUp(self):
        app._chafa_supports.cache_clear()
        self.addCleanup(app._chafa_supports.cache_clear)

    def test_preview_and_viewer(self):
        for supported in (set(), {'--scale=max'}, {'--probe=off', '--scale=max'}):
            with self.subTest(supported=supported), tempfile.TemporaryDirectory() as folder:
                app._chafa_supports.cache_clear()
                probes = []
                frames = []
                path = Path(folder) / 'Screenshot from 2026-12-30 19.57.36@2x.png'
                path.touch()

                def fake(args, **kwargs):
                    self.assertEqual(args[0], 'chafa')
                    if '--version' in args:
                        probes.append(args[1])
                        self.assertEqual(kwargs['stdin'], subprocess.DEVNULL)
                        return subprocess.CompletedProcess(args, int(args[1] not in supported))
                    frames.append(args)
                    for option in ('--probe=off', '--scale=max'):
                        expected = option in supported and (option != '--scale=max' or len(frames) == 1)
                        self.assertEqual(option in args, expected)
                    if args[-1] == '-':
                        self.assertEqual(kwargs['input'], b'frame')
                    else:
                        self.assertEqual(args[-1], str(path))
                    return subprocess.CompletedProcess(args, 0, b'picture', b'')

                with patch.object(app, 'metadata', return_value=[]), patch.object(app.subprocess, 'run', fake):
                    self.assertEqual(app.PreviewCache().get(path, 'kitty', 42, 12)[1], b'picture')
                    self.assertEqual(app.chafa_frame(path, None, 'symbols', 80, 24), b'picture')
                    self.assertEqual(app.chafa_frame(path, b'frame', 'sixels', 80, 24), b'picture')
                self.assertEqual(probes, ['--probe=off', '--scale=max'])
                self.assertIn('--size=42x12', frames[0])
                self.assertIn('--size=80x21', frames[1])

    def test_decode_error_is_visible(self):
        error = subprocess.CompletedProcess([], 1, b'', b'invalid PNG')
        with patch.object(app.subprocess, 'run', return_value=error):
            with self.assertRaisesRegex(RuntimeError, 'invalid PNG'):
                app.chafa_frame(Path('broken.png'), None, 'symbols', 80, 24)
