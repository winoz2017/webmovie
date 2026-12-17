# Python 교육 쇼츠 (Three.js, 9:16)

초등~중등 대상 파이썬 개념을 30초 안팎의 세로(9:16) 쇼츠로 만드는 저장소예요.
모든 영상은 **같은 캐릭터 · 같은 손그림 스케치북 그림체 · 같은 엔진**을 씁니다.
이 문서는 지금의 모습을 그대로 유지하기 위한 기준서예요. 새 영상을 만들 때 여기 적힌 규칙을 바꾸지 마세요.

| 주소 | 화면 |
|---|---|
| `/#/` | 영상 목록 (썸네일 카드) |
| `/#/01-variable` | ① 변수 편 (25.8초, 녹음 음성) |
| `/#/02-data-types` | ② 변수의 데이터(자료형) 편 (37.6초, TTS 임시 나레이션) |

---

## 1. 폴더 구조

```
index.html                 영상 목록 + 해시 라우터 (#/ 목록, #/<slug> 재생 iframe)
videos.json                build.py 가 만드는 목록 (직접 고치지 않음)
lib/three.min.js           Three.js r160 UMD (+ three.LICENSE)
videos/<번호-이름>/
  index.html               영상 한 편 전체 (HTML + CSS + JS 한 파일)
  voice.mp3                녹음 나레이션 (있을 때)
  poster.png               썸네일 540×960
tools/build.py             videos.json + dist/<slug>.html(단일 파일) 생성
tools/envelope.txt         voice.mp3 음량 곡선 뽑는 방법 메모
.githooks/pre-commit       커밋 때 build.py 실행
.github/workflows/pages.yml  main 푸시 → GitHub Pages 배포
```

## 2. 캐릭터 (모든 편 공통 — 바꾸지 않음)

**주황 말랑이 + 보라 음악 헤드폰.** `createRobot()` 함수 (변수 이름만 robot, 실제는 말랑이).

- **몸통:** Lathe 로 깎은 둥근 찹쌀떡 모양, 주황(따뜻한 오렌지) 매트 재질.
- **새싹:** 머리 위 가늘어지는 곡선 튜브 + 끝 구슬. 말할 때·뛸 때 흔들림.
- **헤드폰:** 보라 토러스 머리띠 + 양쪽 컵(원기둥 + 흰 테두리 + 음표 그림 뚜껑).
  음표 뚜껑 회전은 `cap.rotation.z = s > 0 ? π/2 : -π/2` (뒤집히지 않게).
- **얼굴:** 몸통 곡면에 맞춰 휜 평면 + 캔버스 텍스처 (눈·입·볼터치). 눈에 글로우 없음.
- **잉크 외곽선:** 뒤집힌 껍질(BackSide) 갈색 잉크선, 초당 8번 떨림(boil). 투명해질 때는 숨김.
- **표정표 `EXPRESSIONS`:** `[시작, 끝, 눈, 쉴 때 입, 머리 위 아이콘]`
  - 눈: `normal, blink, wink, happy, relax, surprised`
  - 입: `smile, smallOpen, bigOpen, o` — 말하는 동안은 `talkMouth()` 가 음량에 맞춰 자동으로 바꿈
  - 아이콘: `sparkle, note, question, dots, heart, zz`
- **등장 규칙:** 도입에서 크게 등장(통통 뛰며 인사) → 설명 장면에서는 뒤로 빠져 사라짐 →
  정리 장면에서 작게(scale .5) 아래에서 올라와 하트로 마무리.

## 3. 그림체: 손그림 스케치북 (모든 편 공통)

캔버스 3장을 겹칩니다: `#bg`(2D 배경) → `#gl`(Three.js 캐릭터) → `#fx`(2D 손그림 소품) → DOM 글자.

- **배경 `drawSketchbook(t)`:** 크림색 종이 결, 수채 초록 언덕, 웃는 해(오른쪽 위), 낙서 구름, 새, 풀·꽃.
- **소품 `drawProps(t)`:** 캐릭터 외 모든 애니메이션은 3D가 아니라 이 2D 손그림으로 그림.
  - `fxPath` 손떨림 선, `fxInk` 잉크 테두리, `wash` 수채 채색, `handText` 손글씨,
    `sparkleDoodle` 반짝이, `chip`/`valueChip` 값 칩, `boxGeom` 상자 투시, `shadowBlob` 그림자.
- **떨림(boil):** `Math.floor(t * 8)` — 초당 8프레임으로 선이 살짝 바뀜(손그림 느낌). 결정적 난수 `rnd()`.
- **색:** 잉크 `#2b2118`, 종이 `#f4ecd9`, 파랑 `#2f6fd6`, 노랑/주황 `#f08a1c`, 연두 `#4f9a2a`, 강조 주황 `#e8641c`,
  배지 노랑 `#ffd94a`. 자료형 상자: int 파랑, float 초록, str 분홍, bool 노랑 (`02` 의 `TYPES` 표).
- **글꼴:** 손글씨 `Gaegu`(제목·자막·코드), 보조 `Noto Sans KR`.
- **종이 메모 테두리:** `border-radius: 255px 15px 225px 15px/15px 225px 15px 255px` + 잉크 테두리.
- **변수 상자:** 앞면 값 카드 + 끈 달린 이름표(변수 이름) + 뒤로 열리는 뚜껑. 값 칩이 포물선으로 떨어져 들어감.

## 4. 소리

- **효과음 `SFX`:** Web Audio 로 합성 (`pop, blip, ding, chime, whoosh, thump, click, plop, boing, slide, scribble, sparkle`).
  `EVENTS` 표 `[시간, 소리, 인자]` 에 화면 사건 시각을 적어 둠 — 화면이 바뀌면 이 표도 같이 고침.
- **배경 음악:** 펜타토닉 플럭 112bpm + 베이스, 나레이션 아래로 아주 작게.
- **나레이션:**
  - ① 은 `voice.mp3` 가 마스터 시계. 입 모양은 `ENV`(1/30초 음량, `tools/envelope.txt` 참고).
  - ② 는 녹음이 없어 `VOICE`(브라우저 ko-KR TTS)가 `CAPTIONS` 를 시각에 맞춰 읽고, 입 모양은 자막 구간으로 흉내 냄.
    녹음 파일이 생기면 ① 처럼 `<audio>` + `ENV` 방식으로 바꾸고 자막 시각을 녹음에 맞춥니다.

## 5. 영상 한 편의 구조 (`videos/<slug>/index.html`)

시간 `t` 하나로 화면 전체가 결정되는 **결정적 렌더** 입니다. `render(t)` 가 매 프레임:
`cameraAt → updateRobot → updateWorld(배경+소품) → updateOverlay(글자·자막) → renderer.render`.

새 영상에서 바꾸는 부분은 아래뿐이에요 (나머지 엔진은 그대로 복사):

| 부분 | 내용 |
|---|---|
| `<title>`, `<meta name="description">` | 목록에 표시되는 제목·설명 |
| 오버레이 HTML `#overlay` | 큰 제목들 (`data-in`/`data-out` 초로 등장·퇴장) |
| `CAPTIONS` | `[시작, 끝, 자막, (TTS 로 읽을 문장)]` |
| `S`, `DURATION` | 장면 경계와 전체 길이 |
| `EXPRESSIONS` | 장면별 표정 |
| `updateOverlay`, `cameraAt`, `updateRobot` | 코드 카드 타이핑, 카메라 키, 캐릭터 등장·뛰기 시각 |
| `drawProps` 와 장면 소품 함수 | 손그림 소품 애니메이션 |
| `EVENTS` | 효과음 시각 |

### 현재 영상

**① 변수 편** (`01-variable`, 25.8초)
도입(0–5.8) → 전환 → 개념 "변수는 값을 담는 상자!"(7.2–12.7, 보라 열린 상자에 15) →
예시 `age = 15`(12.7–17.5) → 값 변경 `age = 16`(17.5–20.4) → 정리 "변수는 데이터를 기억하는 이름!"(20.4–).
※ 자막 문구는 음성을 받아 적지 못해 추정한 것 — 원고를 받으면 교체.

**② 변수의 데이터(자료형) 편** (`02-data-types`, 37.6초)
도입 "변수에 담는 데이터 종류는?"(0–7, 캐릭터 주위에 15·3.14·"hi"·True 칩) →
정수 int `age = 15`(7.5) → 실수 float `height = 162.5`(12.6) → 문자열 str `name = "민지"`(17.6) →
불 bool `is_student = True → False`(22.6) → `type(162.5)` → `float` 확인(27.6) →
정리 "데이터의 4가지 종류" 2×2 상자 + 캐릭터 하트(31.6–).
자료형 장면 4개는 `TYPES` 표 하나로 제목·상자·효과음이 모두 만들어져요 (장면 안 시간 r: 0.2 제목, 1.1 스티커, 2.0 코드 타이핑, 3.0 값 칩, 3.6 값 카드).

## 6. 새 영상 만드는 순서

1. `videos/02-data-types` 를 `videos/<번호-이름>` 으로 복사 (TTS 버전) — 녹음이 있으면 `01-variable` 을 복사.
2. 위 5번 표의 부분만 고침. 캐릭터·배경·그림체 함수는 건드리지 않음.
3. 녹음이 있으면 `voice.mp3` 를 넣고 `ENV` 를 다시 뽑음 (`tools/envelope.txt`).
4. 확인: `?t=12.5` 로 장면별 정지 화면 확인 → 재생해서 콘솔 오류 없는지 확인.
5. `poster.png` (540×960, 인트로 장면 캡처) 추가.
6. 커밋 → pre-commit 이 `videos.json` 갱신 → `main` 으로 푸시하면 배포.

## 7. 빌드 · 배포

```bash
python3 tools/build.py && python3 -m http.server 8000
```

`http://localhost:8000/#/02-data-types` — fetch 를 쓰므로 파일 더블클릭 말고 웹 서버로 여세요.

- **커밋할 때:** `.githooks/pre-commit` 이 build 를 돌려 `videos.json` 을 함께 커밋. 새로 클론했다면 `git config core.hooksPath .githooks`.
- **배포:** 작업 브랜치와 함께 **`main` 에 바로 푸시**합니다. `pages.yml` 이 빌드해 GitHub Pages 로 올려요.
  처음 한 번 저장소 Settings → Pages → Source 를 **GitHub Actions** 로 바꿔야 배포가 성공합니다 (현재 미설정).
- `dist/<slug>.html` 은 three.js·음성까지 넣은 단일 파일 — 내려받아 오프라인 재생 가능.

## 8. 영상 조작

클릭/스페이스 재생·일시정지, ←/→ 1초 이동, 하단 슬라이더 탐색.
`?t=12.5` 특정 시점 정지 화면, `?rec` 녹화 모드(UI 숨김), `window.renderAt(t)` 프레임 단위 렌더, `window.READY` 폰트 로딩 완료.
