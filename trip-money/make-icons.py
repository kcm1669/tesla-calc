#!/usr/bin/env python3
# 트립 머니북 PWA 아이콘 생성 (여권/여행 가방 모티프, 느린작가 로즈 톤)
from PIL import Image, ImageDraw

S = 4  # supersampling

def rr(draw, box, radius, fill):
    draw.rounded_rectangle(box, radius=radius, fill=fill)

def gradient(size, c1, c2):
    img = Image.new('RGB', (size, size), c1)
    top = Image.new('RGB', (size, size), c2)
    mask = Image.new('L', (size, size))
    md = ImageDraw.Draw(mask)
    for i in range(size):
        md.line([(0, i), (size, i)], fill=int(255 * i / max(1, size - 1)))
    img.paste(top, (0, 0), mask)
    return img

def draw_icon(px, rounded=True, pad_scale=1.0):
    n = px * S
    base = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    grad = gradient(n, (0xfb, 0x71, 0x85), (0xbe, 0x12, 0x3c)).convert('RGBA')
    shape = Image.new('L', (n, n), 0)
    sd = ImageDraw.Draw(shape)
    if rounded:
        sd.rounded_rectangle([0, 0, n - 1, n - 1], radius=int(n * 0.22), fill=255)
    else:
        sd.rectangle([0, 0, n, n], fill=255)
    base.paste(grad, (0, 0), shape)

    d = ImageDraw.Draw(base)
    u = n / 512.0
    def P(v):
        return v * u

    # 콘텐츠를 안전 영역 안으로 축소 (maskable 대응)
    if pad_scale != 1.0:
        inner = base.crop((0, 0, n, n))
        shr = inner.resize((int(n * pad_scale), int(n * pad_scale)), Image.LANCZOS)
        canvas = Image.new('RGBA', (n, n), (0, 0, 0, 0))
        if rounded:
            maskbg = Image.new('L', (n, n), 0)
            ImageDraw.Draw(maskbg).rounded_rectangle([0, 0, n - 1, n - 1], radius=int(n * 0.22), fill=255)
            canvas.paste(grad.resize((n, n)), (0, 0), maskbg)
        else:
            canvas.paste(grad.resize((n, n)), (0, 0))
        canvas.alpha_composite(shr, (int((n - shr.width) / 2), int((n - shr.height) / 2)))
        base = canvas
        d = ImageDraw.Draw(base)

    white = (255, 255, 255, 255)
    deep = (0x9f, 0x12, 0x39, 255)

    # 손잡이 (둥근 아치)
    hw = int(P(16))
    handle_box = [P(206), P(149), P(306), P(249)]
    d.arc(handle_box, start=180, end=360, fill=white, width=hw)
    d.rectangle([P(206) - hw // 2, P(196), P(206) + hw // 2, P(243)], fill=white)
    d.rectangle([P(306) - hw // 2, P(196), P(306) + hw // 2, P(243)], fill=white)

    # 가방 본체
    rr(d, [P(122), P(238), P(390), P(404)], P(32), white)

    # 세로 스트랩 2개
    rr(d, [P(188), P(238), P(212), P(404)], P(8), deep)
    rr(d, [P(300), P(238), P(324), P(404)], P(8), deep)

    # 가운데 잠금장치
    rr(d, [P(238), P(238), P(274), P(292)], P(10), (0xfb, 0x71, 0x85, 255))

    return base.resize((px, px), Image.LANCZOS)

if __name__ == '__main__':
    draw_icon(512).save('icon-512.png')
    draw_icon(192).save('icon-192.png')
    draw_icon(180, rounded=False).save('apple-touch-icon.png')
    draw_icon(512, rounded=False, pad_scale=0.72).save('icon-maskable-512.png')
    draw_icon(32, rounded=False).save('favicon-32.png')
    print('icons written')
