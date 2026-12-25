"""Baut aus den Folgen-Markdown-Dateien und MP3s eine Offline-Podcast-Seite.

Voraussetzungen:
    python -m pip install --user markdown mutagen

Aufruf:
    python werkzeuge/baue_player.py
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import markdown
from mutagen.mp3 import MP3

ROOT = Path(__file__).resolve().parent.parent
FOLGEN = ROOT / "folgen"
AUDIO = ROOT / "audio"
OUT = ROOT / "index.html"

CSS = """
:root{
  --bg:#0b1220; --panel:#111b2e; --panel2:#0e1626; --text:#e6edf7; --muted:#9db0c9;
  --accent:#38e07b; --accent2:#5cc8ff; --line:#22314a; --warn:#ffd166; --code:#0a101c;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:linear-gradient(180deg,#08101c 0,#0b1220 320px,#0b1220 100%);color:var(--text);
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.6}
a{color:var(--accent2)}
.hero{padding:48px 20px 28px;max-width:1180px;margin:0 auto}
.kicker{color:var(--accent);font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:.78rem}
h1{font-size:clamp(2.1rem,5vw,4rem);line-height:1.05;margin:.25em 0 .15em;letter-spacing:-.02em}
.hero p.lead{font-size:clamp(1.05rem,2vw,1.3rem);color:#c9d7ea;max-width:820px;margin:.6em 0 1.2em}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0}
.chip{border:1px solid var(--line);background:rgba(17,27,46,.8);border-radius:999px;padding:6px 12px;font-size:.86rem;color:#cfe0f5}
.chip strong{color:var(--accent)}
.hint{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:12px;padding:14px 16px;max-width:900px;margin:18px 0;color:#d8e3f1;font-size:.95rem}
.layout{display:grid;grid-template-columns:270px minmax(0,1fr);gap:26px;max-width:1180px;margin:0 auto;padding:8px 20px 60px}
nav.toc{position:sticky;top:14px;align-self:start;max-height:calc(100vh - 28px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px}
nav.toc h2{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:4px 6px 10px}
nav.toc a{display:block;padding:8px 9px;border-radius:8px;text-decoration:none;color:#cfe0f5;font-size:.9rem}
nav.toc a:hover{background:#17253d}
nav.toc a span{color:var(--accent);font-weight:700;margin-right:7px;font-variant-numeric:tabular-nums}
main{min-width:0}
.episode{background:var(--panel);border:1px solid var(--line);border-radius:16px;margin:0 0 20px;overflow:hidden;scroll-margin-top:16px}
.ep-head{padding:20px 22px 14px;background:linear-gradient(180deg,rgba(56,224,123,.06),rgba(56,224,123,0))}
.ep-num{display:inline-block;font-size:.78rem;font-weight:800;letter-spacing:.12em;color:#05130b;background:var(--accent);border-radius:6px;padding:3px 8px;margin-bottom:8px}
.ep-head h2{margin:.1em 0 .25em;font-size:clamp(1.35rem,2.6vw,1.9rem);line-height:1.2}
.meta{display:flex;flex-wrap:wrap;gap:8px 18px;color:var(--muted);font-size:.88rem;margin-top:6px}
.audio-row{padding:0 22px 8px}
audio{width:100%;height:42px;accent-color:var(--accent)}
.downloads{display:flex;flex-wrap:wrap;gap:10px;padding:4px 22px 16px;font-size:.86rem}
.downloads a{border:1px solid var(--line);border-radius:8px;padding:5px 10px;text-decoration:none;color:#cfe0f5;background:var(--panel2)}
.downloads a:hover{border-color:var(--accent2)}
details{border-top:1px solid var(--line)}
details>summary{cursor:pointer;padding:14px 22px;font-weight:700;color:#dce8f7;list-style:none;display:flex;align-items:center;gap:10px}
details>summary::-webkit-details-marker{display:none}
details>summary::before{content:"▸";color:var(--accent);font-size:1.05rem;transition:transform .15s ease}
details[open]>summary::before{transform:rotate(90deg)}
details>summary:hover{background:#14223a}
.md{padding:6px 24px 24px;border-top:1px dashed var(--line)}
.md h2{font-size:1.35rem;margin:1.3em 0 .4em;color:#fff}
.md h3{font-size:1.08rem;margin:1.2em 0 .35em;color:var(--accent)}
.md p{margin:.65em 0}
.md ul,.md ol{padding-left:1.35em}
.md li{margin:.3em 0}
.md code{background:var(--code);border:1px solid #1c2b43;border-radius:5px;padding:.08em .36em;font-size:.9em;color:#b8f5cf}
.md pre{background:var(--code);border:1px solid #1c2b43;border-radius:10px;padding:14px 16px;overflow:auto;line-height:1.5}
.md pre code{background:none;border:0;padding:0;color:#d8e7f5;font-size:.88em}
.md blockquote{margin:.8em 0;padding:.2em 1em;border-left:3px solid var(--warn);color:#d6e0ee;background:rgba(255,209,102,.05)}
.md table{border-collapse:collapse;width:100%;margin:.8em 0;font-size:.9rem;display:block;overflow-x:auto}
.md th,.md td{border:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}
.md th{background:#16243a;color:#e9f2fc}
.md a{word-break:break-word}
.footer{max-width:1180px;margin:0 auto;padding:0 20px 60px;color:var(--muted);font-size:.88rem}
@media(max-width:900px){
  .layout{grid-template-columns:1fr;padding-top:0}
  nav.toc{position:static;max-height:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:2px}
  nav.toc h2{grid-column:1/-1}
}
@media print{
  nav.toc,.audio-row,.downloads{display:none}
  body{background:#fff;color:#000}
  .episode,.layout{display:block;border:0;background:#fff}
  details{display:block}
  details>summary{display:none}
  details>.md{display:block!important;border:0;padding:0}
  .md pre,.md code{background:#f4f4f4;color:#000}
}
"""

JS = """
document.querySelectorAll('audio').forEach(a => {
  a.addEventListener('play', () => {
    document.querySelectorAll('audio').forEach(other => { if (other !== a) other.pause(); });
  });
});
"""


def build() -> None:
    ep_files = sorted(FOLGEN.glob("folge-*.md"))
    episodes = []
    total_seconds = 0.0

    for md_path in ep_files:
        raw = md_path.read_text(encoding="utf-8")
        nummer = md_path.name.split("-")[1]
        title_match = re.search(r"^#\s+(.+)$", raw, flags=re.MULTILINE)
        title = title_match.group(1).strip() if title_match else md_path.stem
        body_md = re.sub(r"^#\s+.+\n?", "", raw, count=1, flags=re.MULTILINE)

        # Kopfzeilen (Thema, Echter Fall, Praxisaufgabe, Audio) aus dem Markdown ziehen
        meta = {}
        for line in raw.splitlines():
            m = re.match(r"\*\*(Thema|Echter Fall|Praxisaufgabe|Audio):\*\*\s*(.+)", line.strip())
            if m:
                meta[m.group(1)] = m.group(2).strip()

        md_html = markdown.markdown(
            body_md,
            extensions=["tables", "fenced_code", "sane_lists"],
        )

        audio_path = AUDIO / f"folge-{nummer}.mp3"
        duration_min = None
        if audio_path.exists():
            try:
                length = MP3(audio_path).info.length
                total_seconds += length
                duration_min = f"{length / 60:.1f}".replace(".", ",") + " Min."
            except Exception:
                duration_min = None

        rel = f"folgen/{md_path.name}"
        episodes.append(
            {
                "nummer": nummer,
                "titel": title,
                "meta": meta,
                "body": md_html,
                "audio": audio_path.exists(),
                "audio_rel": f"audio/folge-{nummer}.mp3",
                "md_rel": rel,
                "dauer": duration_min,
            }
        )

    total_min = round(total_seconds / 60)
    anzahl_folgen = len(episodes)
    anzahl_audio = len([e for e in episodes if e["audio"]])
    anzahl_howtos = len([e for e in episodes if e["meta"].get("Praxisaufgabe")])

    toc = "\n".join(
        f'<a href="#folge-{e["nummer"]}"><span>{e["nummer"]}</span>{html.escape(e["titel"].split(" – ", 1)[-1])}</a>'
        for e in episodes
    )

    cards = []
    for i, e in enumerate(episodes):
        meta_chips = []
        if e["meta"].get("Echter Fall"):
            meta_chips.append(f'<span>📌 {html.escape(e["meta"]["Echter Fall"])}</span>')
        if e["meta"].get("Praxisaufgabe"):
            meta_chips.append(f'<span>🛠️ {html.escape(e["meta"]["Praxisaufgabe"])}</span>')
        if e["dauer"]:
            meta_chips.append(f'<span>⏱️ {e["dauer"]}</span>')

        if e["audio"]:
            audio_html = f'''
      <div class="audio-row">
        <audio controls preload="metadata" src="{e["audio_rel"]}">
          Dein Browser kann die Audiodatei nicht abspielen.
          <a href="{e["audio_rel"]}">MP3 herunterladen</a>
        </audio>
      </div>
      <div class="downloads">
        <a href="{e["audio_rel"]}" download>⬇ MP3 herunterladen</a>
        <a href="{e["md_rel"]}">📄 Markdown mit Shownotes</a>
        <a href="#top">↑ Nach oben</a>
      </div>'''
        else:
            audio_html = f'''
      <div class="downloads">
        <span>Audio fehlt noch – mit <code>python werkzeuge/erzeuge_audio.py --nur {e["nummer"]}</code> erzeugen.</span>
        <a href="{e["md_rel"]}">📄 Markdown mit Shownotes</a>
      </div>'''

        open_attr = " open" if i == 0 else ""
        cards.append(
            f'''
    <article class="episode" id="folge-{e["nummer"]}">
      <div class="ep-head">
        <span class="ep-num">FOLGE {e["nummer"]}</span>
        <h2>{html.escape(e["titel"].split(" – ", 1)[-1])}</h2>
        <div class="meta">{"".join(meta_chips)}</div>
      </div>
      {audio_html}
      <details{open_attr}>
        <summary>Shownotes, How-to &amp; Quellen anzeigen</summary>
        <div class="md">{e["body"]}</div>
      </details>
    </article>'''
        )

    page = f'''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Shell &amp; Schild – Hacking von Grund auf</title>
  <style>{CSS}</style>
</head>
<body id="top">
  <header class="hero">
    <div class="kicker">Lern-Podcast für den Büroalltag</div>
    <h1>Shell &amp; Schild</h1>
    <p class="lead">Hacking von Grund auf – mit echten, öffentlich dokumentierten Fällen, klarer Sprache für Menschen mit Bürojob und einer Praxisaufgabe in jeder Folge.</p>
    <div class="chips">
      <span class="chip"><strong>{anzahl_folgen}</strong> Folgen</span>
      <span class="chip"><strong>{anzahl_audio}/{anzahl_folgen}</strong> Audiofolgen</span>
      <span class="chip"><strong>ca. {total_min}</strong> Minuten Audio</span>
      <span class="chip"><strong>{anzahl_howtos}</strong> How-to-Aufgaben</span>
    </div>
    <div class="hint">
      <strong>Bevor du loslegst:</strong> Alle Übungen laufen in deinem eigenen Labor oder auf Übungsplattformen, die ihre Labs ausdrücklich dafür bereitstellen. Teste niemals fremde Geräte, Firmennetze oder Websites ohne schriftliche Erlaubnis. Die Erzählerfigur ist eine Stilfigur; die Fallgeschichten sind real und in jedem Kapitel verlinkt.
    </div>
  </header>
  <div class="layout">
    <nav class="toc" aria-label="Folgen">
      <h2>Folgen</h2>
      {toc}
    </nav>
    <main>
      {"".join(cards)}
    </main>
  </div>
  <footer class="footer">
    <p>Alle Folgen auch als Markdown in <code>folgen/</code>, Audio in <code>audio/</code>, Quellen in <code>quellen.md</code>. Neu bauen mit <code>python werkzeuge/baue_player.py</code>.</p>
  </footer>
  <script>{JS}</script>
</body>
</html>
'''
    OUT.write_text(page, encoding="utf-8")
    print(f"{OUT} geschrieben ({len(episodes)} Folgen, ca. {total_min} Minuten Audio)")


if __name__ == "__main__":
    build()
