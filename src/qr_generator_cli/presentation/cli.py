from pathlib import Path

import typer

from qr_generator_cli.application.use_cases import build_request
from qr_generator_cli.infrastructure.qr_service import create_qr_code, render_ascii_preview, save_png

app = typer.Typer(help="Generate QR codes for text or URLs.")


@app.command()
def generate(
    data: str = typer.Argument(..., help="Text or URL to encode."),
    output: Path | None = typer.Option(None, "--output", "-o", help="Optional PNG output path."),
    preview: bool = typer.Option(True, "--preview/--no-preview", help="Show the QR code in the terminal."),
    box_size: int = typer.Option(10, min=1, help="Pixel size per QR box in PNG output."),
    border: int = typer.Option(4, min=0, help="QR border size."),
    error_correction: str = typer.Option("M", "--error-correction", help="One of L, M, Q, or H."),
    fill_color: str = typer.Option("black", help="Foreground color."),
    back_color: str = typer.Option("white", help="Background color."),
) -> None:
    try:
        request = build_request(
            data=data,
            box_size=box_size,
            border=border,
            error_correction=error_correction,
            fill_color=fill_color,
            back_color=back_color,
            output_path=str(output) if output else None,
            preview=preview,
        )
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from exc

    qr = create_qr_code(request)
    if request.preview:
        typer.echo(render_ascii_preview(qr))

    if request.output_path:
        saved_path = save_png(qr, request.output_path, request.fill_color, request.back_color)
        typer.echo(f"Saved PNG to {saved_path}")


def main() -> None:
    app()


if __name__ == "__main__":
    main()

