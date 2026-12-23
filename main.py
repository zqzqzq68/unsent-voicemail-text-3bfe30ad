"""Write the one unsent text message this entry exists to send."""

from pathlib import Path

MESSAGE = (
    "dad, I still listen to your last voicemail about the leaking tap "
    "just to hear you say my name, and I wish I'd called back that night "
    "instead of meaning to tomorrow."
)


def main() -> None:
    if not 1 <= len(MESSAGE) <= 240:
        raise ValueError("the message must fit the 240-character gate")
    if MESSAGE.count(".") != 1 or not MESSAGE.endswith("."):
        raise ValueError("the message must stay exactly one sentence")
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(MESSAGE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
