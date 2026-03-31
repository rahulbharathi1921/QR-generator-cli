from pathlib import Path

from qr_generator_cli.domain.models import QRRequest

VALID_ERROR_CORRECTION = {"L", "M", "Q", "H"}


def build_request(
    *,
    data: str,
    box_size: int,
    border: int,
    error_correction: str,
    fill_color: str,
    back_color: str,
    output_path: str | None,
    preview: bool,
) -> QRRequest:
    cleaned_data = data.strip()
    if not cleaned_data:
        raise ValueError("Input text must not be empty.")
    if box_size < 1:
        raise ValueError("Box size must be at least 1.")
    if border < 0:
        raise ValueError("Border must be 0 or greater.")

    level = error_correction.upper()
    if level not in VALID_ERROR_CORRECTION:
        allowed = ", ".join(sorted(VALID_ERROR_CORRECTION))
        raise ValueError(f"Invalid error correction level. Use one of: {allowed}.")

    path = Path(output_path).expanduser() if output_path else None
    return QRRequest(
        data=cleaned_data,
        box_size=box_size,
        border=border,
        error_correction=level,
        fill_color=fill_color,
        back_color=back_color,
        output_path=path,
        preview=preview,
    )

