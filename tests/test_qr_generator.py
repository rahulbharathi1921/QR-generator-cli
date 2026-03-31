import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from qr_generator_cli.application.use_cases import build_request


class QRGeneratorTests(unittest.TestCase):
    def test_build_request_rejects_empty_input(self) -> None:
        with self.assertRaises(ValueError):
            build_request(
                data="   ",
                box_size=10,
                border=4,
                error_correction="M",
                fill_color="black",
                back_color="white",
                output_path=None,
                preview=True,
            )

    def test_build_request_normalizes_values(self) -> None:
        request = build_request(
            data="https://example.com",
            box_size=8,
            border=2,
            error_correction="h",
            fill_color="navy",
            back_color="white",
            output_path="outputs/example.png",
            preview=False,
        )
        self.assertEqual(request.error_correction, "H")
        self.assertEqual(request.output_path.name, "example.png")
        self.assertFalse(request.preview)


if __name__ == "__main__":
    unittest.main()
