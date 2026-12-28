import hashlib
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


VERIFY = Path(__file__).resolve().parents[1] / "skill/motion-design/scripts/verify.sh"


class VerifyLoopTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)

    def make_video(self, name, *args):
        path = self.directory / name
        subprocess.run(
            ["ffmpeg", "-v", "error", *args, "-pix_fmt", "yuv420p", str(path)],
            check=True,
        )
        return path

    def verify(self, video, *options):
        return subprocess.run(
            ["bash", str(VERIFY), str(video), *options], text=True, capture_output=True
        )

    def test_visible_jump_fails_unless_the_brief_allows_it(self):
        video = self.make_video(
            "jump.mp4",
            "-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=1",
            "-f", "lavfi", "-i", "color=white:s=64x64:r=30:d=1",
            "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0",
        )
        strict = self.verify(video, "--loop")
        self.assertEqual(strict.returncode, 1, strict.stderr)
        self.assertIn("jump detected", strict.stdout)
        design = self.verify(video, "--loop-expect", "designed")
        self.assertEqual(design.returncode, 0, design.stderr)
        self.assertIn("designed:", design.stdout)
        with video.open("rb") as source:
            self.assertIn(hashlib.file_digest(source, "sha256").hexdigest(), design.stdout)
        self.assertEqual(len(list(self.directory.glob("verify-jump.*"))), 2)

    def test_static_loop_passes_and_single_frame_ignores_old_samples(self):
        video = self.make_video(
            "static.mp4", "-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=1"
        )
        result = self.verify(video, "--loop-expect", "seamless")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no jump detected", result.stdout)
        video.unlink()
        self.make_video(
            "static.mp4", "-f", "lavfi", "-i", "color=black:s=64x64:r=30", "-frames:v", "1"
        )
        result = self.verify(video, "--loop")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("unverified", result.stderr)

    def test_samples_report_actual_variable_rate_timestamps(self):
        video = self.make_video(
            "variable.mp4",
            "-f", "lavfi", "-i", "color=black:s=64x64:r=10:d=0.6",
            "-vf", "setpts=N*N/(10*TB)", "-fps_mode", "vfr",
        )
        result = self.verify(video, "--loop")
        self.assertEqual(result.returncode, 0, result.stderr)
        samples = re.search(r"^samples\s+(.*)$", result.stdout, re.MULTILINE)
        self.assertIsNotNone(samples)
        self.assertIn("2@0.400000s", samples[1])
        self.assertIn("5@2.500000s", samples[1])

    def test_corrupt_input_is_unverified(self):
        video = self.directory / "truncated.mp4"
        video.write_bytes(b"\x00\x00\x00\x18ftypmp42")
        result = self.verify(video, "--loop")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("unverified", result.stderr)


if __name__ == "__main__":
    unittest.main()
