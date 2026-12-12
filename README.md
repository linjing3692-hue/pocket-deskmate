# 포켓 데스크메이트 (Pocket Deskmate)

포근 래서판다와 함께하는 하루 — 할 일, 달력, 가계부, 디데이, 계산기를 한 화면에 담은 미니 웹앱(PWA)입니다.
안드로이드 크롬에서 열고 **홈 화면에 추가(앱 설치)** 하면 바탕화면 아이콘으로 바로 실행됩니다.

- 주소: https://linjing3692-hue.github.io/pocket-deskmate/
- 모든 기록(할 일·가계부·디데이·계산 기록)은 기기 브라우저 저장소(localStorage)에만 저장되며 서버로 보내지 않습니다.
- 인터넷이 잠깐 끊겨도 서비스 워커 캐시로 마지막 화면이 열립니다.
- 색감은 눈이 편한 **뮤트 파스텔(모란디) 톤**입니다. `index.html` 위쪽 `:root`와 `[data-theme="..."]` 변수(`--bg`, `--card`, `--accent`, `--accent-deep`, `--accent-soft`, `--border`, `--text`, `--text-sub`)에 라이트·다크 값을 모두 담아 두었으니, 톤을 바꿀 때는 그 변수만 조정하면 됩니다.
- 앱 아이콘은 🌸 더스티 로즈 하트 달력입니다(마스커블은 안전 영역 80% 배치).

## 파일

| 파일 | 설명 |
| --- | --- |
| `index.html` | 앱 본체 (UI + 로직 전부 포함) |
| `manifest.webmanifest` | 앱 이름·아이콘·standalone 설정 |
| `sw.js` | 오프라인 캐시 서비스 워커 (네트워크 우선) |
| `icon-*.png` | 홈 화면 아이콘 (192 / 512, maskable 포함) |
| `make_icons.py` | 아이콘 생성 스크립트 (Pillow) |
