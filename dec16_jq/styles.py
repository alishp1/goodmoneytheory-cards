# Card styles for Good Money Theory (AP 2026-12-14: more variety + bigger readable text).
# All cards 1080x1350. Text auto-sizes to fill the card. Themes: 'dark' (black) or 'light' (white).
#   tweet(out, avatar, name, handle, text, theme)          own render of a tweet (big text), avatar = png path or None
#   reddit(out, sub, title, body, theme='light')            Reddit-style story card (no username)
#   listcard(out, title, items, theme, blue_last=False)     numbered list card with our header
#   bigtext(out, text, theme)                               plain big statement with our header; [blue] parts allowed
#   avatar_from_capture(capture_png, out_png)               crop the round avatar from an X capture (955px wide zoom)
import re
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
F = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
BLUE = (29, 155, 240)
GMT_BLUE = (0, 150, 255)
THEMES = {'dark': dict(bg=(0, 0, 0), fg=(231, 233, 234), sub=(113, 118, 123)),
          'light': dict(bg=(255, 255, 255), fg=(15, 20, 25), sub=(83, 100, 113))}
OUR_AVATAR = '/mnt/project-files/tools/cards/gmt_avatar.png'


def font(w, s):
    return ImageFont.truetype(F % w, s)


def clean(s):
    return ''.join(ch for ch in s if ord(ch) < 0x2190 or 0x2010 <= ord(ch) <= 0x2026)


def wrap(d, text, f, maxw):
    """text may contain [blue] parts. returns list of lines; each line list of (word, isblue); None = blank line"""
    out = []
    for para in text.split('\n'):
        if not para.strip():
            out.append(None); continue
        toks = []
        for m in re.finditer(r'\[([^\]]*)\]|([^\[]+)', para):
            if m.group(1) is not None:
                toks += [(w, 1) for w in m.group(1).split(' ') if w]
            else:
                toks += [(w, 0) for w in m.group(2).split(' ') if w]
        cur, cw = [], 0
        for w, b in toks:
            if cur and cw + d.textlength(w, font=f) > maxw:
                out.append(cur); cur, cw = [], 0
            cur.append((w, b)); cw += d.textlength(w + ' ', font=f)
        out.append(cur)
    return out


def draw_lines(d, lines, f, x, y, lh, fg, blue=BLUE):
    for l in lines:
        if l is None:
            y += int(lh * 0.6); continue
        xx = x
        for w, b in l:
            d.text((xx, y), w, font=f, fill=blue if b else fg)
            xx += d.textlength(w + ' ', font=f)
        y += lh
    return y


def block_h(lines, lh):
    return sum(int(lh * 0.6) if l is None else lh for l in lines)


def circle(img_path, size):
    a = Image.open(img_path).convert('RGB').resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    return a, m.resize((size, size), Image.LANCZOS)


def badge(d, x, y, r):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=BLUE)
    d.line([(x + r * 0.55, y + r * 1.0), (x + r * 0.9, y + r * 1.35), (x + r * 1.5, y + r * 0.65)], fill=(255, 255, 255), width=max(3, r // 4))


def header(img, d, avatar, name, handle, t, x, y, size, verified=True):
    av = int(size * 2.3)
    if avatar:
        a, m = circle(avatar, av); img.paste(a, (x, y), m)
    else:
        d.ellipse([x, y, x + av, y + av], fill=t['sub'])
    fn, fh = font('Bold', size), font('Regular', int(size * 0.92))
    tx = x + av + int(size * 0.6)
    d.text((tx, y + int(av * 0.06)), name, font=fn, fill=t['fg'])
    if verified:
        bx = tx + d.textlength(name, font=fn) + 10
        badge(d, bx, y + int(av * 0.06) + int(size * 0.12), int(size * 0.45))
    d.text((tx, y + int(av * 0.52)), handle, font=fh, fill=t['sub'])
    return y + av


def fit(d, text, weight, maxw, maxh, start=78, minsize=34, lhf=1.32):
    s = start
    while s > minsize:
        f = font(weight, s); lines = wrap(d, text, f, maxw); lh = int(s * lhf)
        if block_h(lines, lh) <= maxh:
            return f, lines, lh, s
        s -= 2
    f = font(weight, s); return f, wrap(d, text, f, maxw), int(s * lhf), s


def tweet(out, avatar, name, handle, text, theme='dark', verified=True):
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    text = clean(text); name = clean(name).strip()
    f, lines, lh, s = fit(d, text, 'Regular', W - 150, 900, start=96)
    hs = max(34, min(44, int(s * 0.62)))
    total = int(hs * 2.3) + 40 + block_h(lines, lh)
    y = (H - total) // 2
    y = header(img, d, avatar, name, handle, t, 75, y, hs, verified) + 40
    draw_lines(d, lines, f, 75, y, lh, t['fg'])
    img.save(out); return s


def reddit(out, sub, title, body, theme='light'):
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    title, body = clean(title), clean(body)
    x, maxw = 70, W - 140
    for s in range(60, 30, -2):
        ft, fb = font('Bold', s + 6), font('Regular', s - 6)
        lt, lb = wrap(d, title, ft, maxw), wrap(d, body, fb, maxw)
        lht, lhb = int((s + 6) * 1.2), int((s - 6) * 1.4)
        total = 110 + block_h(lt, lht) + 30 + block_h(lb, lhb)
        if total <= H - 140: break
    y = (H - total) // 2
    d.ellipse([x, y, x + 80, y + 80], fill=(255, 69, 0))
    d.ellipse([x + 18, y + 30, x + 62, y + 62], fill=(255, 255, 255))
    d.text((x + 100, y + 14), 'r/' + sub, font=font('Bold', 40), fill=t['fg'])
    y += 110
    y = draw_lines(d, lt, ft, x, y, lht, t['fg']) + 30
    draw_lines(d, lb, fb, x, y, lhb, t['fg'])
    img.save(out)


def our_header(img, d, t, y, size=40):
    return header(img, d, OUR_AVATAR, 'Good Money Theory', '@goodmoneytheory', t, 75, y, size, verified=False)


def listcard(out, title, items, theme='dark', blue_last=False):
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    body = '\n'.join(f'{i+1}. {x}' for i, x in enumerate(items))
    for s in range(60, 28, -2):
        ft, fb = font('Bold', s + 6), font('Regular', s)
        lt, lb = wrap(d, title, ft, W - 150), wrap(d, body, fb, W - 150)
        lht, lhb = int((s + 6) * 1.25), int(s * 1.42)
        total = 92 + 50 + block_h(lt, lht) + 30 + block_h(lb, lhb)
        if total <= H - 150: break
    y = (H - total) // 2
    y = our_header(img, d, t, y) + 50
    y = draw_lines(d, lt, ft, 75, y, lht, t['fg']) + 30
    last = None
    for i in range(len(lb)):
        if lb[i] and re.match(r'\d+\.$', lb[i][0][0]): last = i
    for i, l in enumerate(lb):
        col = GMT_BLUE if (blue_last and last is not None and i >= last) else t['fg']
        draw_lines(d, [l], fb, 75, y, lhb, col); y += lhb
    img.save(out)


def bigtext(out, text, theme='dark'):
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    f, lines, lh, s = fit(d, clean(text), 'Bold', W - 150, 850, start=84, lhf=1.25)
    total = 92 + 60 + block_h(lines, lh)
    y = (H - total) // 2
    y = our_header(img, d, t, y) + 60
    draw_lines(d, lines, f, 75, y, lh, t['fg'], blue=GMT_BLUE)
    img.save(out); return s


def avatar_from_capture(cap, out):
    im = Image.open(cap).convert('RGB')
    k = im.size[0] / 955
    im.crop((int(26 * k), int(18 * k), int(92 * k), int(84 * k))).save(out)


if __name__ == '__main__':
    import sys
    print('import styles and call tweet/reddit/listcard/bigtext')


def rant(out, lead, lines, closer, theme='light'):
    """Josh-style relatable list card: bold lead line, short paragraphs, punchy closer. Header = our account."""
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    lead, closer = clean(lead), clean(closer)
    lines = [clean(x) for x in lines]
    x, maxw = 80, W - 160
    for s in range(50, 26, -1):
        fl, fb = font('Bold', s), font('SemiBold', s)
        ll = wrap(d, lead, fl, maxw); lh = int(s * 1.3)
        paras = [wrap(d, p, fb, maxw) for p in lines]
        cl = [wrap(d, c, fl, maxw) for c in closer.split('\n')]
        gap = int(s * 0.75)
        total = 92 + 40 + block_h(ll, lh) + gap + sum(block_h(p, lh) + gap for p in paras) + sum(block_h(c, lh) for c in cl)
        if total <= H - 150: break
    y = (H - total) // 2
    y = header(img, d, OUR_AVATAR, 'Good Money Theory', '@goodmoneytheory', t, x, y, 40, verified=False) + 40
    y = draw_lines(d, ll, fl, x, y, lh, t['fg']) + gap
    for p in paras:
        y = draw_lines(d, p, fb, x, y, lh, t['fg']) + gap
    for c in cl:
        y = draw_lines(d, c, fl, x, y, lh, t['fg'])
    img.save(out); return s


AVATAR_HD = '/mnt/project-files/tools/cards/gmt_avatar_hd.png'


def photocard(out, text, photo, theme='dark', photo_frac=0.56):
    """Jaquel-style post (AP 2026-12-15): our header + ONE short punchy line + a real stock photo
    (Pixabay/Pexels, never AI) below with rounded corners. 1080x1350. [blue] parts allowed."""
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    M = 64
    ph_h = int(H * photo_frac)
    f, lines, lh, s = fit(d, clean(text), 'Medium', W - 2 * M, H - ph_h - 300, start=64, minsize=40, lhf=1.3)
    hs = 38
    total = int(hs * 2.3) + 36 + block_h(lines, lh) + 44 + ph_h
    y = max(50, (H - total) // 2)
    y = header(img, d, AVATAR_HD, 'Good Money Theory', '@goodmoneytheory', t, M, y, hs, verified=False) + 36
    y = draw_lines(d, lines, f, M, y, lh, t['fg'], blue=GMT_BLUE) + 44
    p = Image.open(photo).convert('RGB'); pw = W - 2 * M; ph = min(ph_h, H - y - 50)
    r = max(pw / p.width, ph / p.height); p = p.resize((int(p.width * r) + 1, int(p.height * r) + 1), Image.LANCZOS)
    l = (p.width - pw) // 2; tp = (p.height - ph) // 2; p = p.crop((l, tp, l + pw, tp + ph))
    m = Image.new('L', (pw * 2, ph * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw * 2 - 1, ph * 2 - 1], 56, fill=255)
    img.paste(p, (M, y), m.resize((pw, ph), Image.LANCZOS))
    from PIL import ImageChops
    bb = ImageChops.difference(img, Image.new('RGB', (W, H), t['bg'])).getbbox()
    if bb:
        c = img.crop((0, bb[1], W, bb[3])); img = Image.new('RGB', (W, H), t['bg']); img.paste(c, (0, (H - c.height) // 2))
    img.save(out); return s


def onliner(out, text, theme='dark'):
    """Jaquel-style text-only post: our header + one or two sentences, medium weight, lots of air."""
    t = THEMES[theme]; img = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(img)
    M = 80
    f, lines, lh, s = fit(d, clean(text), 'Medium', W - 2 * M, 820, start=84, minsize=44, lhf=1.3)
    hs = 42
    total = int(hs * 2.3) + 44 + block_h(lines, lh)
    y = (H - total) // 2
    y = header(img, d, AVATAR_HD, 'Good Money Theory', '@goodmoneytheory', t, M, y, hs, verified=False) + 44
    draw_lines(d, lines, f, M, y, lh, t['fg'], blue=GMT_BLUE)
    img.save(out); return s
