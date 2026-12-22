"""Erzeugt aus allen Folgen-Markdown-Dateien MP3-Dateien.

Voraussetzung:
    python -m pip install --user edge-tts

Aufruf (aus dem Podcast-Ordner):
    python werkzeuge/erzeuge_audio.py
    python werkzeuge/erzeuge_audio.py --nur 01
"""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    sys.exit(
        "edge-tts fehlt. Bitte zuerst installieren:\n"
        "    python -m pip install --user edge-tts"
    )

ROOT = Path(__file__).resolve().parent.parent
FOLGEN = ROOT / "folgen"
AUDIO = ROOT / "audio"

VOICE = "de-DE-ChristophNeural"
RATE = "-5%"
PITCH = "-2Hz"


def audio_skript(markdown: str) -> str:
    """Liest den Abschnitt '## Audio-Skript' bis zum nächsten '## '."""
    match = re.search(
        r"^##\s+Audio-Skript\s*$(.*?)(?=^##\s+|\Z)",
        markdown,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ValueError("Abschnitt '## Audio-Skript' nicht gefunden")
    text = match.group(1)

    # Markdown bereinigen, damit die Sprachausgabe nicht stockt.
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^\s*[-*]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*#+\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


async def synthesize(text: str, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(
        text,
        voice=VOICE,
        rate=RATE,
        pitch=PITCH,
    )
    await communicate.save(str(out))


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--nur",
        help="Nur Folgen mit dieser Nummer erzeugen, z. B. 01 oder 07.",
    )
    args = parser.parse_args()

    files = sorted(FOLGEN.glob("folge-*.md"))
    if args.nur:
        files = [p for p in files if p.name.startswith(f"folge-{args.nur.zfill(2)}-")]
    if not files:
        sys.exit("Keine Folgendateien gefunden.")

    for md in files:
        nummer = md.name.split("-")[1]
        text = audio_skript(md.read_text(encoding="utf-8"))
        out = AUDIO / f"folge-{nummer}.mp3"
        print(f"Erzeuge {out.name} ({len(text)} Zeichen) ...", flush=True)

        for versuch in range(1, 4):
            try:
                await asyncio.wait_for(synthesize(text, out), timeout=240)
                break
            except Exception as exc:  # Netzwerkfehler, Timeout usw.
                print(f"  Versuch {versuch} fehlgeschlagen: {exc!r}", flush=True)
                out.unlink(missing_ok=True)
                if versuch == 3:
                    raise
                await asyncio.sleep(3)

    print("Fertig.")


if __name__ == "__main__":
    asyncio.run(main())
