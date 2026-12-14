# 무지개 웨딩홀 방탈출 그림 만들기 (직접 그린 SVG)
# 실행: python3 gen.py  → 이 폴더에 SVG 파일이 만들어져요.
# 영화 스틸컷이나 포스터는 쓰지 않고, 모두 도형으로 새로 그렸어요. (배경·장면 JPG는 Canva AI 그림)
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
DEFS = '''<defs>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1cf7c"/><stop offset=".5" stop-color="#d9a54a"/><stop offset="1" stop-color="#b9852f"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#97a3b5"/><stop offset="1" stop-color="#4f5b6e"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8723f"/><stop offset="1" stop-color="#6e4125"/></linearGradient>
<linearGradient id="hutblue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb3e6"/><stop offset="1" stop-color="#3b82c4"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#f4b84c" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c4" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></linearGradient>
</defs>'''


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{DEFS}{body}</svg>'


def save(name, w, h, body):
    with open(os.path.join(HERE, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg(w, h, body))


# ---------- 웨딩 플래너 캐릭터 6명 (200 x 300) ----------
def planner(shirt, pants, skin, hair, hairstyle, headgear, item):
    b = '<ellipse cx="100" cy="286" rx="60" ry="10" fill="#000" opacity=".22"/>'
    b += f'<rect x="72" y="200" width="22" height="78" rx="8" fill="{pants}"/><rect x="106" y="200" width="22" height="78" rx="8" fill="{pants}"/>'
    b += '<rect x="64" y="268" width="34" height="16" rx="7" fill="#2a2118"/><rect x="102" y="268" width="34" height="16" rx="7" fill="#2a2118"/>'
    # 몸과 정장 조끼, 나비넥타이, 가슴 꽃
    b += f'<rect x="58" y="120" width="84" height="90" rx="24" fill="{shirt}"/>'
    b += '<path d="M78 124 l22 34 l22 -34" fill="#fbf5e6"/><path d="M90 128 l10 8 l10 -8 v12 l-10 -6 l-10 6 z" fill="#c4553c"/>'
    b += '<circle cx="124" cy="146" r="7" fill="#f2a7a0"/><circle cx="124" cy="146" r="3" fill="#ffd98a"/>'
    b += '<rect x="66" y="160" width="20" height="12" rx="3" fill="#f4e8cc"/><path d="M70 166 h12" stroke="#8b6bbf" stroke-width="2"/>'  # 이름표
    # 팔
    b += f'<rect x="40" y="128" width="20" height="62" rx="10" fill="{shirt}"/><circle cx="50" cy="192" r="10" fill="{skin}"/>'
    b += f'<rect x="138" y="128" width="20" height="40" rx="10" fill="{shirt}" transform="rotate(-20 148 128)"/><circle cx="152" cy="164" r="10" fill="{skin}"/>'
    # 머리
    if hairstyle == 'long':
        b += f'<path d="M58 70 q-6 60 10 76 h64 q16 -16 10 -76 z" fill="{hair}"/>'
    b += f'<rect x="90" y="104" width="20" height="20" fill="{skin}"/><circle cx="100" cy="74" r="40" fill="{skin}"/>'
    if hairstyle == 'short':
        b += f'<path d="M60 72 q0 -40 40 -40 q40 0 40 40 q-8 -18 -40 -18 q-32 0 -40 18 z" fill="{hair}"/>'
    elif hairstyle == 'bun':
        b += f'<circle cx="100" cy="30" r="14" fill="{hair}"/><path d="M60 70 q2 -34 40 -34 q38 0 40 34 q-20 -12 -40 -10 q-20 -2 -40 10 z" fill="{hair}"/>'
    elif hairstyle == 'curly':
        b += ''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="{hair}"/>' for x, y in ((66, 60), (80, 44), (100, 38), (120, 44), (134, 60)))
    else:
        b += f'<path d="M60 70 q2 -26 40 -28 q38 2 40 28 q-20 -10 -40 -8 q-20 -2 -40 8 z" fill="{hair}"/>'
    if headgear == 'flower':
        b += ''.join(f'<circle cx="{132 + 8 * math.cos(k * 1.256):.1f}" cy="{48 + 8 * math.sin(k * 1.256):.1f}" r="6" fill="#f2a7a0"/>' for k in range(5)) + '<circle cx="132" cy="48" r="4" fill="#ffd98a"/>'
    elif headgear == 'headset':
        b += '<path d="M60 74 q0 -46 40 -46 q40 0 40 46" fill="none" stroke="#2a2f3a" stroke-width="7"/><rect x="52" y="66" width="14" height="22" rx="6" fill="#2a2f3a"/><rect x="134" y="66" width="14" height="22" rx="6" fill="#2a2f3a"/><path d="M58 86 q4 18 26 18" fill="none" stroke="#2a2f3a" stroke-width="3"/><circle cx="86" cy="104" r="4" fill="#2a2f3a"/>'
    elif headgear == 'hijab':
        b += '<path d="M56 78 q0 -50 44 -50 q44 0 44 50 v40 q-44 18 -88 0 z" fill="#3f7a6e"/><circle cx="100" cy="78" r="32" fill="' + skin + '"/>'
    # 얼굴
    b += '<circle cx="86" cy="80" r="4.5" fill="#2a2118"/><circle cx="114" cy="80" r="4.5" fill="#2a2118"/>'
    b += '<path d="M90 94 q10 8 20 0" fill="none" stroke="#2a2118" stroke-width="3" stroke-linecap="round"/>'
    b += '<circle cx="78" cy="92" r="5" fill="#e88b7a" opacity=".45"/><circle cx="122" cy="92" r="5" fill="#e88b7a" opacity=".45"/>'
    b += f'<g transform="translate(152 158)">{item}</g>'
    return b


ITEMS = {
    'bouquet': '<path d="M-6 0 l6 30 l6 -30 z" fill="#4f9a6a"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>' for x, y, c in ((-10, -6, '#f2a7a0'), (6, -10, '#ffd98a'), (-2, -18, '#c9b6e4'), (12, 2, '#7fb6d6'), (-14, 6, '#e8a33d'))) + '<rect x="-8" y="10" width="16" height="6" fill="#fbf5e6"/>',
    'camera': '<rect x="-20" y="-12" width="40" height="28" rx="5" fill="#2a2118"/><circle cx="0" cy="2" r="10" fill="#4f5b6e" stroke="#97a3b5" stroke-width="3"/><rect x="-14" y="-18" width="12" height="7" rx="2" fill="#2a2118"/><circle cx="12" cy="-6" r="3" fill="#ffd98a"/>',
    'cake': '<rect x="-20" y="2" width="40" height="18" rx="3" fill="#fbf5e6" stroke="#e6d3a8" stroke-width="2"/><rect x="-14" y="-12" width="28" height="15" rx="3" fill="#fbf5e6" stroke="#e6d3a8" stroke-width="2"/><rect x="-8" y="-24" width="16" height="13" rx="3" fill="#fbf5e6" stroke="#e6d3a8" stroke-width="2"/><circle cx="0" cy="-28" r="4" fill="#c4553c"/><path d="M-20 10 h40" stroke="#f2a7a0" stroke-width="3"/>',
    'mic': '<g transform="rotate(-35)"><rect x="-2" y="-40" width="5" height="54" fill="#4f5b6e"/><rect x="-9" y="-62" width="19" height="26" rx="9" fill="#6d7a8f"/><path d="M-6 -58 v18 M0 -58 v18 M6 -58 v18" stroke="#97a3b5" stroke-width="1.5"/></g>',
    'ring': '<rect x="-18" y="-10" width="36" height="28" rx="6" fill="#8b6bbf"/><rect x="-18" y="-22" width="36" height="14" rx="6" fill="#a68bd0" transform="rotate(-18 -18 -8)"/><circle cx="0" cy="-2" r="8" fill="none" stroke="url(#brass)" stroke-width="4"/><path d="M-4 -12 l4 -6 l4 6 z" fill="#d6f0ff"/>',
    'invite': '<rect x="-18" y="-14" width="38" height="28" rx="3" fill="#fbf5e6" stroke="#b9852f" stroke-width="2" transform="rotate(10)"/><path d="M-18 -14 l19 14 l19 -14" fill="none" stroke="#b9852f" stroke-width="2" transform="rotate(10)"/><circle cx="2" cy="2" r="5" fill="#c4553c" transform="rotate(10)"/>',
}
AV = {
    'bouquet': ('#f2a7a0', '#3d5a8c', '#f0c9a8', '#2a1b2e', 'long', 'flower'),
    'camera': ('#7fb6d6', '#2a2f3a', '#7a4a2c', '#1b1416', 'curly', 'none'),
    'cake': ('#e3e8ef', '#5a3a24', '#e2b48e', '#4a2f20', 'bun', 'none'),
    'mic': ('#c9b6e4', '#3d5a8c', '#c99067', '#1b1416', 'short', 'headset'),
    'ring': ('#9fd18b', '#4f5b6e', '#f0c9a8', '#6b3f22', 'short', 'none'),
    'invite': ('#e8a33d', '#3f7a6e', '#e2b48e', '#2a1b2e', 'none', 'hijab'),
}
for k, v in AV.items():
    save('av_' + k, 200, 300, planner(*v, ITEMS[k]))

# ---------- 소문 로봇 (200 x 200): 들은 말을 그대로 퍼뜨리는 고장 난 안내 로봇 ----------
robot = '<ellipse cx="100" cy="186" rx="56" ry="9" fill="#000" opacity=".22"/>'
robot += '<rect x="50" y="150" width="100" height="24" rx="12" fill="#3a404d"/><circle cx="68" cy="174" r="12" fill="#1b2740"/><circle cx="132" cy="174" r="12" fill="#1b2740"/>'
robot += '<path d="M56 152 q0 -74 44 -74 q44 0 44 74 z" fill="#a68bd0" stroke="#6d5b94" stroke-width="3"/>'
robot += '<rect x="68" y="102" width="64" height="28" rx="14" fill="#1b2740"/><circle cx="87" cy="116" r="6" fill="#ffd98a"/><circle cx="113" cy="116" r="6" fill="#ffd98a"/>'
robot += '<rect x="78" y="136" width="44" height="8" rx="4" fill="#fbf5e6"/><path d="M82 140 h4 M90 140 h4 M98 140 h4 M106 140 h4 M114 140 h4" stroke="#6d5b94" stroke-width="3"/>'
robot += '<rect x="96" y="50" width="8" height="30" fill="#4f5b6e"/><circle cx="100" cy="44" r="12" fill="#ffd98a"/><circle cx="100" cy="44" r="24" fill="#ffd98a" opacity=".3"/>'
robot += '<path d="M146 80 q30 -6 34 -30 q-2 -20 -26 -20 h-14 q-24 0 -24 20 q0 16 16 22 l-4 14 z" fill="#fbf5e6" stroke="#6d5b94" stroke-width="3"/><circle cx="148" cy="50" r="3" fill="#6d5b94"/><circle cx="158" cy="50" r="3" fill="#6d5b94"/><circle cx="168" cy="50" r="3" fill="#6d5b94"/>'
save('robot', 200, 200, robot)


# ---------- 상자 4개 (400 x 400) ----------
def padlock(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 v-22 q0 -24 22 -24 q22 0 22 24 v22" fill="none" stroke="#97a3b5" stroke-width="9"/>'
            '<rect x="-34" y="-4" width="68" height="58" rx="10" fill="url(#brass)" stroke="#8a5f1e" stroke-width="3"/>'
            + ''.join(f'<rect x="{-28 + i * 14}" y="14" width="11" height="22" rx="2" fill="#2a2118"/><rect x="{-26 + i * 14}" y="21" width="7" height="8" fill="#f4e8cc"/>' for i in range(4)) +
            '</g>')


shadow = '<ellipse cx="200" cy="372" rx="160" ry="16" fill="#000" opacity=".22"/>'
# 1. 주방 냉장고
b = shadow + '<rect x="100" y="30" width="200" height="330" rx="22" fill="#e3eef5" stroke="#7fb6d6" stroke-width="6"/>'
b += '<path d="M100 140 h200" stroke="#7fb6d6" stroke-width="6"/><rect x="270" y="60" width="10" height="56" rx="5" fill="#97a3b5"/><rect x="270" y="164" width="10" height="80" rx="5" fill="#97a3b5"/>'
b += '<rect x="122" y="56" width="58" height="40" rx="3" fill="#fbf5e6" transform="rotate(-6 150 76)"/><path d="M130 70 h40 M130 80 h30" stroke="#6b6257" stroke-width="3" transform="rotate(-6 150 76)"/>'
b += '<circle cx="200" cy="60" r="10" fill="#c4553c"/><circle cx="230" cy="86" r="10" fill="#3e7fc1"/><circle cx="196" cy="104" r="9" fill="#4f9a6a"/>'
b += padlock(200, 252, 1.2)
save('box_fridge', 400, 400, b)
# 2. 연회장 축하 카드함
b = shadow + '<rect x="80" y="120" width="240" height="240" rx="14" fill="#fbf5e6" stroke="#b9852f" stroke-width="6"/>'
b += '<rect x="80" y="120" width="240" height="40" rx="12" fill="#f2d8a8"/><rect x="150" y="130" width="100" height="12" rx="6" fill="#8a5f1e"/>'
for i, (x, c) in enumerate(((130, '#f2a7a0'), (190, '#c9b6e4'), (250, '#9fd18b'))):
    b += f'<rect x="{x - 32}" y="40" width="64" height="88" rx="4" fill="{c}" stroke="#fff" stroke-width="3" transform="rotate({(i - 1) * 12} {x} 120)"/>'
b += '<path d="M200 54 c-10 -16 -36 -6 -22 14 l22 20 l22 -20 c14 -20 -12 -30 -22 -14 z" fill="#c4553c"/>'
b += padlock(200, 262, 1.2)
save('box_cards', 400, 400, b)
# 3. 정원의 낚시 바구니
b = shadow + '<path d="M60 160 h280 l-24 190 h-232 z" fill="#c9a56a" stroke="#6e4125" stroke-width="6"/>'
b += ''.join(f'<path d="M{70 + i * 9} {190 + i * 36} h{260 - i * 18}" stroke="#8c5a34" stroke-width="5"/>' for i in range(5))
b += ''.join(f'<path d="M{100 + i * 50} 164 l{-4 + i * 1} 182" stroke="#8c5a34" stroke-width="5"/>' for i in range(5))
b += '<path d="M120 160 q80 -120 160 0" fill="none" stroke="#6e4125" stroke-width="12"/>'
b += '<path d="M300 40 l-120 150" stroke="#5a3a24" stroke-width="7"/><path d="M300 40 q40 60 10 120" fill="none" stroke="#d6e6f3" stroke-width="2"/>'
b += '<path d="M110 150 q40 -30 90 0 q-50 26 -90 0 z M110 150 l-24 -14 v28 z" fill="#6f8f6a"/><circle cx="186" cy="146" r="4" fill="#1b1416"/>'
b += padlock(200, 236, 1.2)
save('box_basket', 400, 400, b)
# 4. 선물 보관실 선물 상자
b = shadow + '<rect x="70" y="150" width="260" height="200" rx="10" fill="#8b6bbf" stroke="#5a3a7a" stroke-width="5"/>'
b += '<rect x="56" y="118" width="288" height="50" rx="10" fill="#a68bd0" stroke="#5a3a7a" stroke-width="5"/>'
b += '<rect x="184" y="118" width="32" height="232" fill="#ffd98a"/><path d="M200 118 q-70 -70 -80 -20 q0 30 80 20 q70 -70 80 -20 q0 30 -80 20" fill="#ffd98a" stroke="#c98b1f" stroke-width="4"/>'
b += ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x, y, c in ((100, 200, '#f2a7a0'), (290, 220, '#9fd18b'), (110, 320, '#7fb6d6'), (290, 320, '#f2a7a0')))
b += padlock(200, 238, 1.2)
save('box_gift', 400, 400, b)

# ---------- 단서 소품 4개 (240 x 240) ----------
sh = '<ellipse cx="120" cy="222" rx="80" ry="10" fill="#000" opacity=".22"/>'
# 대기실 게시판 (준비 일정표)
p = sh + '<rect x="40" y="40" width="160" height="150" rx="6" fill="#8c5a34" stroke="#5a3a24" stroke-width="5"/><rect x="52" y="52" width="136" height="126" fill="#c9a56a"/>'
p += '<rect x="62" y="62" width="64" height="50" fill="#fbf5e6" transform="rotate(-4 94 87)"/><rect x="132" y="68" width="48" height="60" fill="#fde2e0"/><rect x="70" y="122" width="100" height="44" fill="#fff6dc"/>'
p += '<circle cx="94" cy="62" r="5" fill="#c4553c"/><circle cx="156" cy="68" r="5" fill="#3e7fc1"/><circle cx="120" cy="122" r="5" fill="#4f9a6a"/>'
p += '<path d="M80 136 h80 M80 148 h56" stroke="#6b6257" stroke-width="4"/><rect x="108" y="190" width="24" height="26" fill="#5a3a24"/>'
save('prop_board', 240, 240, p)
# 주방 메뉴판
p = sh + '<path d="M70 214 l50 -40 l50 40" fill="none" stroke="#5a3a24" stroke-width="8"/>'
p += '<rect x="56" y="30" width="128" height="160" rx="8" fill="#2f3b33" stroke="#8c5a34" stroke-width="8"/>'
p += '<path d="M76 60 h88 M76 84 h70 M76 104 h80 M76 124 h60 M76 144 h76" stroke="#f4e8cc" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
p += '<circle cx="160" cy="166" r="9" fill="#f2a7a0"/><circle cx="144" cy="168" r="7" fill="#ffd98a"/>'
save('prop_menu', 240, 240, p)
# 연회장 벽의 가족사진
p = sh + '<rect x="36" y="44" width="168" height="140" rx="6" fill="url(#brass)" stroke="#8a5f1e" stroke-width="4"/><rect x="50" y="58" width="140" height="112" fill="#fde9cf"/>'
p += '<rect x="50" y="138" width="140" height="32" fill="#9fd18b"/>'
for x, skin, c in ((66, '#f0c9a8', '#3d5a8c'), (88, '#7a4a2c', '#e8a33d'), (110, '#e2b48e', '#c4553c'), (132, '#c99067', '#8b6bbf'), (154, '#f0c9a8', '#4f9a6a'), (176, '#7a4a2c', '#3f7a6e')):
    p += f'<circle cx="{x}" cy="108" r="9" fill="{skin}"/><rect x="{x - 9}" y="117" width="18" height="30" rx="7" fill="{c}"/>'
save('prop_photo', 240, 240, p)
# 정원 스피커
p = sh + '<rect x="112" y="120" width="16" height="96" fill="#4f5b6e"/>'
p += '<path d="M60 60 l90 -30 v120 l-90 -30 z" fill="#fbf5e6" stroke="#8b6bbf" stroke-width="5"/><rect x="34" y="58" width="32" height="64" rx="8" fill="#8b6bbf"/>'
p += '<path d="M168 60 q16 30 0 60 M184 46 q28 44 0 88" fill="none" stroke="#ffd98a" stroke-width="6" stroke-linecap="round"/>'
p += ''.join(f'<circle cx="{x}" cy="176" r="7" fill="{c}"/>' for x, c in ((100, '#f2a7a0'), (120, '#ffd98a'), (140, '#9fd18b')))
save('prop_speaker', 240, 240, p)

# ---------- 예식홀 문 (600 x 800): 꽃 아치가 있는 두 짝 문 ----------
v = '<rect width="600" height="800" fill="#2a1f3d"/>'
v += '<path d="M60 790 v-520 q0 -240 240 -240 q240 0 240 240 v520 z" fill="#4a3a66"/>'
v += '<path d="M100 780 v-500 q0 -200 200 -200 q200 0 200 200 v500 z" fill="#fbf5e6" stroke="#b9852f" stroke-width="8"/>'
v += '<path d="M300 84 v696" stroke="#b9852f" stroke-width="6"/>'
v += ''.join(f'<rect x="{x}" y="{y}" width="150" height="150" rx="10" fill="none" stroke="#e6d3a8" stroke-width="5"/>' for x in (125, 325) for y in (460,))
cols = ['#f2a7a0', '#ffd98a', '#9fd18b', '#7fb6d6', '#c9b6e4', '#e8a33d']
for i in range(19):
    a = math.pi * (1 - i / 18)
    x = 300 + 236 * math.cos(a)
    y = 270 - 236 * math.sin(a)
    v += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{cols[i % 6]}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#fff6dc"/>'
v += '<circle cx="300" cy="290" r="100" fill="#e6d3a8" stroke="#8a5f1e" stroke-width="6"/><circle cx="300" cy="290" r="78" fill="url(#brass)" stroke="#8a5f1e" stroke-width="5"/>'
v += ''.join(f'<rect x="296" y="{290 - 74}" width="8" height="18" fill="#5a3a10" transform="rotate({k * 36} 300 290)"/>' for k in range(10))
v += '<path d="M300 318 c-18 -22 -46 -6 -32 18 l32 26 l32 -26 c14 -24 -14 -40 -32 -18 z" fill="#c4553c" transform="translate(0 -40)"/>'
for i, col in enumerate(['#3e7fc1', '#4f9a6a', '#e08a3c', '#8b6bbf']):
    x = 150 + i * 100
    v += f'<circle cx="{x}" cy="680" r="30" fill="#4a3a66" stroke="{col}" stroke-width="9"/><circle cx="{x}" cy="673" r="8" fill="#1b1426"/><rect x="{x - 4}" y="673" width="8" height="20" fill="#1b1426"/>'
save('vault', 600, 800, v)

# ---------- 편지지 (600 x 800): 꽃 테두리 웨딩 편지지 ----------
L = '<rect x="10" y="10" width="580" height="780" rx="10" fill="#fbf5e6"/><rect x="26" y="26" width="548" height="748" rx="8" fill="none" stroke="#e6d3a8" stroke-width="3"/>'
L += '<circle cx="480" cy="680" r="70" fill="#f2d8e0" opacity=".35"/><circle cx="110" cy="150" r="50" fill="#e0e8f2" opacity=".35"/>'
fl = ['#f2a7a0', '#ffd98a', '#9fd18b', '#7fb6d6', '#c9b6e4', '#e8a33d']
for i in range(13):
    for y in (44, 756):
        x = 60 + i * 40
        L += f'<circle cx="{x}" cy="{y}" r="9" fill="{fl[i % 6]}"/><circle cx="{x}" cy="{y}" r="3" fill="#fff6dc"/>'
L += '<path d="M60 44 h480 M60 756 h480" stroke="#7fb06a" stroke-width="2" opacity=".6"/>'
L += '<path d="M300 66 c-8 -12 -26 -4 -16 10 l16 14 l16 -14 c10 -14 -8 -22 -16 -10 z" fill="#c4553c" opacity=".8"/>'
with open(os.path.join(HERE, 'letter.svg'), 'w', encoding='utf-8') as f:
    f.write(svg(600, 800, L).replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
print('done')
