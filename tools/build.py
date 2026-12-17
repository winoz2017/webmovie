"""index.html + lib/three.min.js + assets/voice.mp3 -> dist/variable-shorts.html (single file)."""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'index.html').read_text(encoding='utf-8')
three = (root / 'lib/three.min.js').read_text(encoding='utf-8')
mp3 = base64.b64encode((root / 'assets/voice.mp3').read_bytes()).decode()
html = html.replace('<script src="lib/three.min.js"></script>', '<script>' + three + '</script>')
html = html.replace('src="assets/voice.mp3"', 'src="data:audio/mpeg;base64,' + mp3 + '"')
out = root / 'dist/variable-shorts.html'; out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8'); print(out, out.stat().st_size)
