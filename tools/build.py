"""영상 목록(videos.json)과 단일 파일 배포본(dist/)을 만든다.

videos/<slug>/index.html 이 하나 생기면 자동으로 목록과 라우트(#/<slug>)에 추가된다.
  - 제목: <title>,  설명: <meta name="description">
  - 썸네일: videos/<slug>/poster.png (있을 때)
  - dist/<slug>.html: three.js 와 음성을 넣은 단일 HTML (오프라인 재생·공유용)
"""
import base64, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEOS = ROOT / 'videos'
DIST = ROOT / 'dist'
MIME = {'.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.m4a': 'audio/mp4', '.ogg': 'audio/ogg',
        '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp'}


def meta(html, pattern):
    m = re.search(pattern, html, re.I | re.S)
    return m.group(1).strip() if m else ''


def inline(folder, html):
    """상대 경로 script/audio/img 를 파일 내용으로 바꿔 넣는다."""
    def script(m):
        path = (folder / m.group(1)).resolve()
        return '<script>' + path.read_text(encoding='utf-8') + '</script>' if path.is_file() else m.group(0)
    html = re.sub(r'<script src="(?!https?:)([^"]+)"></script>', script, html)

    def media(m):
        path = (folder / m.group(2)).resolve()
        if not path.is_file() or path.suffix.lower() not in MIME:
            return m.group(0)
        data = base64.b64encode(path.read_bytes()).decode()
        return f'{m.group(1)}="data:{MIME[path.suffix.lower()]};base64,{data}"'
    return re.sub(r'(src)="(?!https?:|data:)([^"]+\.(?:mp3|wav|m4a|ogg|png|jpg|webp))"', media, html)


def main():
    items = []
    for page in sorted(VIDEOS.glob('*/index.html')):
        folder, slug = page.parent, page.parent.name
        html = page.read_text(encoding='utf-8')
        poster = next((p.name for p in (folder / n for n in ('poster.png', 'poster.jpg', 'poster.webp')) if p.is_file()), None)
        items.append({
            'slug': slug,
            'title': meta(html, r'<title>(.*?)</title>') or slug,
            'description': meta(html, r'<meta\s+name="description"\s+content="([^"]*)"'),
            'path': f'videos/{slug}/',
            'poster': f'videos/{slug}/{poster}' if poster else None,
            'download': f'dist/{slug}.html',
        })
        DIST.mkdir(exist_ok=True)
        (DIST / f'{slug}.html').write_text(inline(folder, html), encoding='utf-8')
    (ROOT / 'videos.json').write_text(json.dumps({'videos': items}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'videos.json: {len(items)}개', *[f'  #/{v["slug"]}  {v["title"]}' for v in items], sep='\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
