#!/usr/bin/env python3
"""포켓 데스크메이트 PWA 아이콘 생성.

선택된 아이콘: 🌸 더스티 로즈 하트 달력 (뮤트 파스텔 + 회색 한 방울 톤).
달력 후보 1번(cand-1-rose) 스타일을 그대로 1024 기준으로 다시 그려서
모든 PWA 규격(48~512, maskable 192/512, apple-touch 180)을 만든다.
maskable 아이콘은 안전 영역을 고려해 80% 크기로 가운데 배치한다.
"""
from PIL import Image, ImageDraw

BASE = 512          # 원본 좌표 기준
CANVAS = 1024       # 렌더링 캔버스

BG_TOP = (244, 239, 240)
BG_BOT = (232, 223, 226)
HEADER = (214, 168, 178)
BODY = (251, 248, 246)
INK = (92, 78, 82)
ACCENT = (204, 138, 152)
RING = (242, 235, 232)
DOT = (224, 214, 216, 255)


def vertical_gradient(size, top, bottom):
    img = Image.new("RGBA", (1, size), top)
    px = img.load()
    for y in range(size):
        t = y / max(size - 1, 1)
        px[0, y] = (
            int(top[0] + (bottom[0] - top[0]) * t),
            int(top[1] + (bottom[1] - top[1]) * t),
            int(top[2] + (bottom[2] - top[2]) * t),
            255,
        )
    return img.resize((size, size), Image.BILINEAR)


def draw_heart(d, cx, cy, r, fill):
    d.ellipse([cx - r, cy - r * 0.65, cx + r * 0.08, cy + r * 0.43], fill=fill)
    d.ellipse([cx - r * 0.08, cy - r * 0.65, cx + r, cy + r * 0.43], fill=fill)
    d.polygon([
        (cx - r * 0.94, cy + r * 0.05),
        (cx + r * 0.94, cy + r * 0.05),
        (cx, cy + r * 1.05),
    ], fill=fill)


def draw_calendar_icon(canvas=CANVAS, scale=1.0):
    img = vertical_gradient(canvas, BG_TOP, BG_BOT)
    d = ImageDraw.Draw(img, "RGBA")

    cx = cy = canvas / 2.0
    k = canvas / BASE * scale

    def X(v):
        return cx + (v - BASE / 2.0) * k

    def Y(v):
        return cy + (v - BASE / 2.0) * k

    def box(x0, y0, x1, y1):
        return [X(x0), Y(y0), X(x1), Y(y1)]

    def lw(w):
        return max(1, round(w * k))

    r = lambda v: v * k  # noqa: E731

    # 부드러운 그림자
    d.rounded_rectangle(box(82, 118, 434, 434), radius=r(54), fill=(80, 70, 75, 22))

    # 달력 본체 (채우기)
    x0, y0, x1, y1 = 80, 108, 432, 424
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=r(52), fill=BODY)

    # 상단 헤더 띠 (채우기) — 아래 모서리는 직각으로 채워 넣는다
    d.rounded_rectangle(box(x0, y0, x1, y0 + 106), radius=r(52), fill=HEADER)
    d.rectangle([X(x0), Y(y0 + 52), X(x1), Y(y0 + 106)], fill=HEADER)

    # 본체 테두리를 맨 위에 그려 헤더 윗모서리와 매끈하게 잇는다
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=r(52), outline=INK, width=lw(7))
    d.line([(X(x0) + lw(3), Y(y0 + 106)), (X(x1) - lw(3), Y(y0 + 106))], fill=INK, width=lw(6))

    # 고리 2개
    for rx in (168, 344):
        d.rounded_rectangle(box(rx - 14, 72, rx + 14, 134), radius=r(14), fill=RING, outline=INK, width=lw(6))

    # 날짜 칸 3x2 + 가운데 하트
    cols = (154, 256, 358)
    rows = (268, 352)
    for ri, ry in enumerate(rows):
        for ci, ccx in enumerate(cols):
            if ri == 0 and ci == 1:
                draw_heart(d, X(ccx), Y(ry), r(24), ACCENT)
            else:
                d.ellipse(box(ccx - 16, ry - 16, ccx + 16, ry + 16), fill=DOT)

    return img


def save(img, path, size):
    img.resize((size, size), Image.LANCZOS).save(path, "PNG", optimize=True)


if __name__ == "__main__":
    full = draw_calendar_icon(CANVAS, 1.0)
    full.save("icon-source-1024.png")  # .gitignore 대상
    for size in (48, 72, 96, 144, 192, 256, 384, 512):
        save(full, f"icon-{size}.png", size)
    save(full, "apple-touch-icon.png", 180)

    # maskable: 안전 영역(80%) 안에 달력이 들어오도록 축소 배치
    maskable = draw_calendar_icon(CANVAS, 0.80)
    save(maskable, "icon-maskable-512.png", 512)
    save(maskable, "icon-maskable-192.png", 192)
    print("icons written")
