from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class QRRequest:
    data: str
    box_size: int = 10
    border: int = 4
    error_correction: str = "M"
    fill_color: str = "black"
    back_color: str = "white"
    output_path: Path | None = None
    preview: bool = True

