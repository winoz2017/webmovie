# Python 교육 쇼츠 (Three.js, 9:16)

`index.html` 이 영상 목록 겸 라우터예요.

| 주소 | 화면 |
|---|---|
| `/#/` | 영상 목록 (썸네일 카드) |
| `/#/01-variable` | ① 변수 편 재생 |

## 새 영상 추가 = 폴더 하나 만들기

```
videos/<번호-이름>/index.html   ← 장면 (필수, <title>·<meta name="description"> 이 목록에 표시)
videos/<번호-이름>/voice.mp3    ← 음성 (상대 경로로 참조)
videos/<번호-이름>/poster.png   ← 썸네일 (선택)
```

`python3 tools/build.py` 가 `videos/*/index.html` 을 찾아 `videos.json`(목록·라우트)과
`dist/<이름>.html`(three.js·음성을 넣은 단일 파일)을 만들어요.

- **커밋할 때:** `.githooks/pre-commit` 이 build 를 돌려 `videos.json` 을 함께 커밋해요.
  새로 클론했다면 한 번만 `git config core.hooksPath .githooks`.
- **main 에 푸시하면:** `.github/workflows/pages.yml` 이 다시 빌드해서 GitHub Pages 로 배포해요.
  처음 한 번 저장소 Settings → Pages → Source 를 **GitHub Actions** 로 바꿔 주세요.

## 로컬 미리보기

```bash
python3 tools/build.py && python3 -m http.server 8000
```

`http://localhost:8000/#/01-variable` — fetch 를 쓰므로 파일을 더블클릭하지 말고 웹 서버로 여세요.

## 영상 조작

클릭/스페이스 재생·일시정지, ←/→ 1초 이동, 하단 슬라이더 탐색.
`?t=12.5` 특정 시점 정지 화면, `window.renderAt(t)` 프레임 단위 렌더.
