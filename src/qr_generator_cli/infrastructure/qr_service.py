from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H, ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q

from qr_generator_cli.domain.models import QRRequest

ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}


def create_qr_code(request: QRRequest) -> qrcode.QRCode:
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_LEVELS[request.error_correction],
        box_size=request.box_size,
        border=request.border,
    )
    qr.add_data(request.data)
    qr.make(fit=True)
    return qr


def render_ascii_preview(qr: qrcode.QRCode) -> str:
    return "\n".join("".join("##" if cell else "  " for cell in row) for row in qr.get_matrix())


def save_png(qr: qrcode.QRCode, output_path: Path, fill_color: str, back_color: str) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image = qr.make_image(fill_color=fill_color, back_color=back_color)
    image.save(output_path)
    return output_path

