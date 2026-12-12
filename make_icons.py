#!/usr/bin/env python3
"""포켓 데스크메이트 PWA 아이콘 생성 (포근 래서판다, 파스텔 톤)."""
from PIL import Image, ImageDraw

S = 1024
INK = (69, 41, 30, 255)        # #45291E
FUR = (217, 91, 50, 255)       # #D95B32
FUR_D = (201, 78, 40, 255)     # #C94E28
CREAM = (255, 253, 248, 255)   # #FFFDF8
BLUSH = (255, 154, 164, 235)
NOSE = (140, 51, 26, 255)      # #8C331A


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


def draw_redpanda(canvas_size=S, scale=1.0):
    """scale 1.0 = 캐릭터가 캔버스의 약 78% 차지 (마스커블 안전 영역 고려)."""
    img = vertical_gradient(canvas_size, (255, 246, 248), (255, 225, 233))
    d = ImageDraw.Draw(img, "RGBA")

    cx = canvas_size / 2
    cy = canvas_size * 0.55
    k = canvas_size / 1024 * scale

    def X(v):
        return cx + (v - 512) * k

    def Y(v):
        return cy + (v - 512) * k

    def R(v):
        return v * k

    # 귀 (흰 테두리 삼각형 + 안쪽 주황)
    lw = max(2, int(R(20)))
    ears = [
        [(300, 400), (250, 205), (445, 300)],
        [(724, 400), (774, 205), (579, 300)],
    ]
    for pts in ears:
        d.polygon([(X(pts[0][0]), Y(pts[0][1])), (X(pts[1][0]), Y(pts[1][1])),
                   (X(pts[2][0]), Y(pts[2][1]))], fill=CREAM, outline=INK, width=lw)
    inner = [
        [(322, 360), (295, 245), (410, 305)],
        [(702, 360), (729, 245), (614, 305)],
    ]
    for pts in inner:
        d.polygon([(X(pts[0][0]), Y(pts[0][1])), (X(pts[1][0]), Y(pts[1][1])),
                   (X(pts[2][0]), Y(pts[2][1]))], fill=FUR_D)

    # 얼굴
    d.ellipse([X(212), Y(290), X(812), Y(830)], fill=FUR, outline=INK, width=lw)

    # 눈썹 무늬
    d.ellipse([X(330), Y(378), X(460), Y(432)], fill=CREAM)
    d.ellipse([X(564), Y(378), X(694), Y(432)], fill=CREAM)

    # 볼 (흰 털)
    d.ellipse([X(258), Y(560), X(430), Y(700)], fill=CREAM)
    d.ellipse([X(594), Y(560), X(766), Y(700)], fill=CREAM)

    # 주둥이
    d.ellipse([X(392), Y(618), X(632), Y(800)], fill=CREAM)

    # 볼터치
    d.ellipse([X(300), Y(660), X(388), Y(716)], fill=BLUSH)
    d.ellipse([X(636), Y(660), X(724), Y(716)], fill=BLUSH)

    # 눈
    for ex in (400, 624):
        d.ellipse([X(ex - 42), Y(492), X(ex + 42), Y(578)], fill=INK)
        d.ellipse([X(ex - 26), Y(504), X(ex - 4), Y(528)], fill=(255, 255, 255, 255))
        d.ellipse([X(ex + 10), Y(552), X(ex + 24), Y(568)], fill=(255, 255, 255, 200))

    # 코
    d.ellipse([X(470), Y(596), X(554), Y(650)], fill=INK)

    # 입 (미소)
    d.arc([X(470), Y(636), X(554), Y(706)], start=20, end=160, fill=INK, width=max(2, int(R(18))))

    # 귀여운 하트 한 점
    d.ellipse([X(700), Y(300), X(760), Y(360)], fill=(255, 133, 161, 190))
    d.ellipse([X(750), Y(300), X(810), Y(360)], fill=(255, 133, 161, 190))
    d.polygon([(X(700), Y(335)), (X(810), Y(335)), (X(755), Y(400))],
              fill=(255, 133, 161, 190))
    return img


def save(img, path, size):
    img.resize((size, size), Image.LANCZOS).save(path, "PNG", optimize=True)


if __name__ == "__main__":
    full = draw_redpanda(S, 1.0)
    full.save("icon-source-1024.png")
    for size in (48, 72, 96, 144, 192, 256, 384, 512):
        save(full, f"icon-{size}.png", size)
    save(full, "apple-touch-icon.png", 180)
    # 마스커블(안전 영역 80%): 캐릭터를 조금 줄여 여백 확보
    maskable = draw_redpanda(S, 0.82)
    save(maskable, "icon-maskable-512.png", 512)
    save(maskable, "icon-maskable-192.png", 192)
    print("icons written")
