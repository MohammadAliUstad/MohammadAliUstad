import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# (file, label, colour on navy)
icons = [
    ('kotlin', 'Kotlin', '7F52FF'),
    ('android', 'Android', '3DDC84'),
    ('androidstudio', 'Studio', '3DDC84'),
    ('jetpackcompose', 'Compose', '4285F4'),
    ('materialdesign', 'Material', 'E3E3E3'),
    ('gradle', 'Gradle', '7FD3E0'),
    ('ktor', 'Ktor', '3E9BFF'),
    ('sqlite', 'SQLite', '5AB4E6'),
    ('firebase', 'Firebase', 'FF7A2E'),
    ('googlecloud', 'Cloud', '4285F4'),
    ('googlegemini', 'Gemini', 'A58BE0'),
    ('claude', 'Claude', 'D97757'),
    ('onnx', 'ONNX', '4D8CFF'),
    ('typescript', 'TypeScript', '3178C6'),
    ('nodedotjs', 'Node.js', '5FA04E'),
    ('figma', 'Figma', 'F24E1E'),
    ('postman', 'Postman', 'FF6C37'),
    ('git', 'Git', 'F05032'),
    ('github', 'GitHub', 'FFFFFF'),
    ('googleplay', 'Play', '3DDC84'),
]

T, G, PER_ROW = 76, 18, 10
ROW_H = T + 46
W = PER_ROW * T + (PER_ROW - 1) * G + 8
H = 2 * ROW_H + 24

tiles = ''
for k, (f, label, col) in enumerate(icons):
    path = re.search(r'<path d="([^"]+)"', open(f'si/{f}.svg', encoding='utf-8').read()).group(1)
    row, colm = divmod(k, PER_ROW)
    x = 4 + colm * (T + G)
    y = 14 + row * ROW_H
    tiles += f'''  <g>
    <rect x="{x}" y="{y}" width="{T}" height="{T}" rx="8" fill="#18304D" stroke="#F5C842" stroke-opacity=".18"/>
    <g transform="translate({x + T / 2 - 18} {y + T / 2 - 18}) scale(1.5)"><path d="{path}" fill="#{col}"/></g>
    <text x="{x + T / 2}" y="{y + T + 22}" text-anchor="middle" class="lbl">{label}</text>
  </g>
'''

css = """
    .lbl { font: 600 13px 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif; fill: #9FB4CC; }
"""

names = ', '.join(i[1] for i in icons)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{names}">
  <style>{css}  </style>
{tiles}</svg>
'''
open('../assets/tech-stack-v4.svg', 'w', encoding='utf-8', newline='\n').write(svg)
print(W, H, len(icons))
