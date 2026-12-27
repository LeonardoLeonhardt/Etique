import math

def star(cx, cy, r, fill='#FFC83D', pts=4, inner=0.38):
    p = []
    for i in range(pts * 2):
        a = -math.pi / 2 + i * math.pi / pts
        rr = r if i % 2 == 0 else r * inner
        p.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{fill}"/>'

def pent(cx, cy, r, rot=-90):
    return ' '.join(f'{cx + r * math.cos(math.radians(rot + 72 * i)):.1f},{cy + r * math.sin(math.radians(rot + 72 * i)):.1f}' for i in range(5))

ball = f'''<defs><clipPath id="clip-ball"><circle cx="50" cy="50" r="38"/></clipPath></defs>
<circle cx="50" cy="50" r="38" fill="#fff" stroke="#1E293B" stroke-width="3"/>
<g clip-path="url(#clip-ball)" fill="#1E293B" stroke="#1E293B" stroke-width="2.2" stroke-linejoin="round">
<polygon points="{pent(50,50,12)}"/>
{''.join(f'<line x1="{50+12*math.cos(math.radians(-90+72*i)):.1f}" y1="{50+12*math.sin(math.radians(-90+72*i)):.1f}" x2="{50+27*math.cos(math.radians(-90+72*i)):.1f}" y2="{50+27*math.sin(math.radians(-90+72*i)):.1f}" fill="none"/>' for i in range(5))}
{''.join(f'<polygon points="{pent(50+38*math.cos(math.radians(-90+72*i+36)),50+38*math.sin(math.radians(-90+72*i+36)),11,-90+72*i+36)}"/>' for i in range(5))}
</g>
<path d="M30 28 Q38 22 48 22" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>'''

ICONS = {
'unicornio': '''
<path d="M36 40C14 42 8 66 16 88C26 72 34 66 46 58Z" fill="#F472B6"/>
<path d="M38 44C22 50 18 68 26 84C32 72 38 66 48 60Z" fill="#A78BFA"/>
<path d="M42 48C32 54 30 66 34 78C38 70 42 66 50 62Z" fill="#38BDF8"/>
<ellipse cx="54" cy="60" rx="26" ry="23" fill="#fff" stroke="#E9D5FF" stroke-width="2.5"/>
<ellipse cx="68" cy="70" rx="15" ry="12" fill="#fff" stroke="#E9D5FF" stroke-width="2.5"/>
<path d="M40 42L44 26L54 38Z" fill="#fff" stroke="#E9D5FF" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M56 38L65 6L72 38Z" fill="#FFC83D" stroke="#F59E0B" stroke-width="2" stroke-linejoin="round"/>
<path d="M58 30L69 26M60 22L68 19" stroke="#F59E0B" stroke-width="2" stroke-linecap="round"/>
<path d="M46 56q5 5 10 0" stroke="#5B21B6" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="47" cy="67" r="4.5" fill="#FBCFE8"/>
<circle cx="73" cy="69" r="1.6" fill="#C4B5FD"/><path d="M68 77q4 3 8 0" stroke="#C4B5FD" stroke-width="2" fill="none" stroke-linecap="round"/>''',
'dinossauros': '''
<path d="M24 72Q6 74 8 90Q24 88 34 80Z" fill="#22C55E"/>
<ellipse cx="46" cy="68" rx="28" ry="22" fill="#4ADE80"/>
<path d="M26 54L30 38L38 52ZM38 50L44 34L50 49ZM50 48L58 34L62 50Z" fill="#FB923C"/>
<circle cx="62" cy="38" r="21" fill="#4ADE80"/>
<ellipse cx="48" cy="78" rx="15" ry="11" fill="#BBF7D0"/>
<ellipse cx="36" cy="88" rx="9" ry="6" fill="#22C55E"/><ellipse cx="58" cy="88" rx="9" ry="6" fill="#22C55E"/>
<circle cx="68" cy="33" r="5" fill="#fff"/><circle cx="69.5" cy="34" r="2.6" fill="#14532D"/>
<path d="M60 46q8 7 17 0" stroke="#14532D" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="56" cy="44" r="3" fill="#86EFAC"/><circle cx="76" cy="40" r="2" fill="#16A34A"/>''',
'futebol': ball,
'princesas': '''
<polygon points="16,74 16,34 34,54 50,24 66,54 84,34 84,74" fill="#FACC15" stroke="#CA8A04" stroke-width="3" stroke-linejoin="round"/>
<rect x="16" y="72" width="68" height="14" rx="4" fill="#FDE047" stroke="#CA8A04" stroke-width="3"/>
<circle cx="16" cy="32" r="6" fill="#F472B6"/><circle cx="50" cy="21" r="6.5" fill="#38BDF8"/><circle cx="84" cy="32" r="6" fill="#F472B6"/>
<circle cx="32" cy="79" r="4" fill="#F472B6"/><circle cx="50" cy="79" r="4.5" fill="#38BDF8"/><circle cx="68" cy="79" r="4" fill="#F472B6"/>
<path d="M30 50L36 64M70 50L64 64" stroke="#FEF08A" stroke-width="3" stroke-linecap="round"/>''',
'games': '''
<path d="M24 34H76C90 34 96 52 92 70C89 82 78 82 72 72L68 66H32L28 72C22 82 11 82 8 70C4 52 10 34 24 34Z" fill="#6366F1" stroke="#4338CA" stroke-width="3" stroke-linejoin="round"/>
<rect x="21" y="46" width="22" height="8" rx="3" fill="#fff"/><rect x="28" y="39" width="8" height="22" rx="3" fill="#fff"/>
<circle cx="68" cy="43" r="4.8" fill="#FACC15"/><circle cx="68" cy="61" r="4.8" fill="#34D399"/><circle cx="59" cy="52" r="4.8" fill="#38BDF8"/><circle cx="77" cy="52" r="4.8" fill="#FB7185"/>
<circle cx="46" cy="58" r="2.6" fill="#C7D2FE"/><circle cx="54" cy="58" r="2.6" fill="#C7D2FE"/>''',
'espaco': '''
<path d="M50 6C68 22 72 52 64 76H36C28 52 32 22 50 6Z" fill="#fff" stroke="#94A3B8" stroke-width="3" stroke-linejoin="round"/>
<path d="M50 6C60 16 64 28 65 40H35C36 28 40 16 50 6Z" fill="#EF4444"/>
<circle cx="50" cy="52" r="9" fill="#38BDF8" stroke="#1D4ED8" stroke-width="3"/><circle cx="47" cy="49" r="2.6" fill="#fff"/>
<path d="M36 62L20 80L36 76ZM64 62L80 80L64 76Z" fill="#6366F1" stroke="#4338CA" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M40 76H60L50 96Z" fill="#FB923C"/><path d="M45 76H55L50 88Z" fill="#FDE047"/>
STARS''',
'oceano': '''
<path d="M74 58Q90 44 92 28Q99 50 88 62Q99 64 95 78Q80 74 72 68Z" fill="#0EA5E9"/>
<ellipse cx="46" cy="60" rx="32" ry="23" fill="#38BDF8"/>
<path d="M18 66Q46 92 76 66Q70 82 46 83Q24 82 18 66Z" fill="#E0F2FE"/>
<circle cx="30" cy="54" r="4.5" fill="#fff"/><circle cx="31" cy="55" r="2.4" fill="#0C4A6E"/>
<path d="M20 64q8 6 16 0" stroke="#0C4A6E" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<circle cx="38" cy="62" r="3.4" fill="#7DD3FC"/>
<path d="M42 36V26M42 26Q36 18 30 20M42 26Q48 18 54 20" stroke="#7DD3FC" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<path d="M6 90Q16 84 26 90T46 90T66 90T86 90" stroke="#0EA5E9" stroke-width="4" fill="none" stroke-linecap="round"/>''',
'carros': '''
<path d="M26 52L35 32H65L76 52Z" fill="#F43F5E" stroke="#BE123C" stroke-width="3" stroke-linejoin="round"/>
<path d="M33 49L39 37H49V49ZM53 49V37H62L69 49Z" fill="#BAE6FD"/>
<rect x="10" y="48" width="80" height="26" rx="10" fill="#FB7185" stroke="#BE123C" stroke-width="3"/>
<rect x="78" y="55" width="9" height="7" rx="3" fill="#FDE047"/>
<circle cx="29" cy="76" r="11" fill="#1E293B"/><circle cx="29" cy="76" r="4.6" fill="#CBD5E1"/>
<circle cx="71" cy="76" r="11" fill="#1E293B"/><circle cx="71" cy="76" r="4.6" fill="#CBD5E1"/>
<path d="M2 54H12M0 62H9" stroke="#38BDF8" stroke-width="3" stroke-linecap="round"/>''',
'flores': '''
<path d="M50 52V92" stroke="#16A34A" stroke-width="5" stroke-linecap="round"/>
<path d="M50 80Q30 80 24 64Q42 62 50 78Z" fill="#4ADE80"/><path d="M50 72Q68 72 76 56Q58 54 50 70Z" fill="#22C55E"/>
<g fill="#F472B6" stroke="#DB2777" stroke-width="2">
<ellipse cx="50" cy="20" rx="9" ry="14"/><ellipse cx="50" cy="20" rx="9" ry="14" transform="rotate(60 50 36)"/><ellipse cx="50" cy="20" rx="9" ry="14" transform="rotate(120 50 36)"/>
<ellipse cx="50" cy="20" rx="9" ry="14" transform="rotate(180 50 36)"/><ellipse cx="50" cy="20" rx="9" ry="14" transform="rotate(240 50 36)"/><ellipse cx="50" cy="20" rx="9" ry="14" transform="rotate(300 50 36)"/></g>
<circle cx="50" cy="36" r="9" fill="#FACC15" stroke="#F59E0B" stroke-width="2.5"/>''',
'robos': '''
<path d="M50 24V12" stroke="#64748B" stroke-width="4" stroke-linecap="round"/><circle cx="50" cy="10" r="5.5" fill="#F43F5E"/>
<rect x="12" y="42" width="9" height="20" rx="4" fill="#64748B"/><rect x="79" y="42" width="9" height="20" rx="4" fill="#64748B"/>
<rect x="20" y="24" width="60" height="50" rx="14" fill="#CBD5E1" stroke="#64748B" stroke-width="3"/>
<rect x="28" y="34" width="44" height="22" rx="9" fill="#0F172A"/>
<circle cx="40" cy="45" r="6" fill="#22D3EE"/><circle cx="60" cy="45" r="6" fill="#22D3EE"/><circle cx="42" cy="43" r="2" fill="#fff"/><circle cx="62" cy="43" r="2" fill="#fff"/>
<rect x="36" y="62" width="28" height="7" rx="3.5" fill="#fff" stroke="#64748B" stroke-width="2"/><path d="M43 62V69M50 62V69M57 62V69" stroke="#64748B" stroke-width="2"/>
<rect x="34" y="76" width="32" height="12" rx="4" fill="#94A3B8"/>''',
'arcoiris': '''
<path d="M10 72A40 40 0 0 1 90 72" stroke="#F43F5E" stroke-width="7" fill="none"/>
<path d="M17 72A33 33 0 0 1 83 72" stroke="#FB923C" stroke-width="7" fill="none"/>
<path d="M24 72A26 26 0 0 1 76 72" stroke="#FACC15" stroke-width="7" fill="none"/>
<path d="M31 72A19 19 0 0 1 69 72" stroke="#34D399" stroke-width="7" fill="none"/>
<path d="M38 72A12 12 0 0 1 62 72" stroke="#38BDF8" stroke-width="7" fill="none"/>
<g fill="#fff" stroke="#BAE6FD" stroke-width="2"><circle cx="16" cy="76" r="9"/><circle cx="29" cy="80" r="9"/><circle cx="8" cy="82" r="7"/>
<circle cx="84" cy="76" r="9"/><circle cx="71" cy="80" r="9"/><circle cx="92" cy="82" r="7"/><rect x="12" y="78" width="22" height="11" rx="5.5" stroke="none"/><rect x="66" y="78" width="22" height="11" rx="5.5" stroke="none"/></g>
STARS2''',
'gatinhos': '''
<path d="M20 44L18 14L42 30ZM80 44L82 14L58 30Z" fill="#FB923C" stroke="#EA580C" stroke-width="3" stroke-linejoin="round"/>
<path d="M24 36L24 22L35 30ZM76 36L76 22L65 30Z" fill="#FBCFE8"/>
<ellipse cx="50" cy="56" rx="34" ry="30" fill="#FDBA74" stroke="#EA580C" stroke-width="3"/>
<path d="M50 28V38M40 30L42 38M60 30L58 38" stroke="#EA580C" stroke-width="3" stroke-linecap="round"/>
<circle cx="38" cy="52" r="6" fill="#fff"/><circle cx="62" cy="52" r="6" fill="#fff"/><circle cx="39" cy="53" r="3.4" fill="#1E293B"/><circle cx="63" cy="53" r="3.4" fill="#1E293B"/>
<path d="M45 62L55 62L50 68Z" fill="#F472B6"/><path d="M50 68Q44 76 38 72M50 68Q56 76 62 72" stroke="#7C2D12" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<path d="M10 58H24M11 66L24 62M90 58H76M89 66L76 62" stroke="#7C2D12" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="29" cy="64" r="4" fill="#FCA5A5" opacity=".7"/><circle cx="71" cy="64" r="4" fill="#FCA5A5" opacity=".7"/>''',
}
ICONS['pop'] = '''
<path d="M18 62V48C18 28 32 16 50 16s32 12 32 32v14" stroke="#7C3AED" stroke-width="7" fill="none" stroke-linecap="round"/>
<rect x="10" y="52" width="18" height="30" rx="8" fill="#EC4899" stroke="#BE185D" stroke-width="3"/>
<rect x="72" y="52" width="18" height="30" rx="8" fill="#38BDF8" stroke="#0369A1" stroke-width="3"/>
<path d="M44 40q6-8 12 0l-6 14z" fill="#FACC15"/>'''
ICONS['fazendinha'] = '''
<path d="M14 88V44L50 14l36 30v44z" fill="#EF4444" stroke="#B91C1C" stroke-width="3" stroke-linejoin="round"/>
<path d="M36 88V58h28v30" fill="#fff" stroke="#B91C1C" stroke-width="3"/><path d="M36 58l28 30M64 58L36 88" stroke="#B91C1C" stroke-width="3"/>
<rect x="42" y="28" width="16" height="12" rx="2" fill="#fff"/>'''
ICONS['escola'] = '''
<path d="M14 90V46L50 14l36 32v44z" fill="#FDE68A" stroke="#B45309" stroke-width="3" stroke-linejoin="round"/>
<path d="M8 48L50 10l42 38" fill="none" stroke="#DC2626" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="40" y="60" width="20" height="30" rx="2" fill="#2563EB"/><circle cx="50" cy="38" r="7" fill="#fff" stroke="#B45309" stroke-width="2"/>'''
ICONS['escola2'] = ICONS['escola']
ICONS['exploradores'] = ICONS['escola']
ICONS['pandinha'] = ICONS['escola']
ICONS['espaco'] = ICONS['espaco'].replace('STARS', star(18, 24, 8) + star(84, 20, 6, '#FDE047') + star(86, 54, 5, '#A5B4FC'))
ICONS['arcoiris'] = ICONS['arcoiris'].replace('STARS2', star(50, 14, 7) + star(14, 30, 5, '#FDE047'))

# id, nome, cor A, cor B, destaque
THEMES = [
 ('gatinhos', 'Gatinhos e Casinha', '#E0F2FE', '#FCE7F3', '#EC4899'),
 ('princesas', 'Reino Encantado', '#F5E9FF', '#FCE7F3', '#A855F7'),
 ('pop', 'Pop e Música', '#E0E7FF', '#FAE8FF', '#9333EA'),
 ('fazendinha', 'Fazendinha Feliz', '#DCFCE7', '#FEF9C3', '#16A34A'),
 ('escola', 'Turminha Azul', '#DBEAFE', '#FEF9C3', '#2563EB'),
 ('escola2', 'Turminha Rosa', '#FCE7F3', '#FEF9C3', '#DB2777'),
 ('exploradores', 'Pequenos Exploradores', '#DCFCE7', '#FEF3C7', '#15803D'),
 ('espaco', 'Espaço', '#DBEAFE', '#E0E7FF', '#1D4ED8'),
 ('futebol', 'Futebol', '#E0F2FE', '#DCFCE7', '#0EA5E9'),
 ('dinossauros', 'Dinossauros', '#DCFCE7', '#ECFCCB', '#16A34A'),
 ('carros', 'Carros', '#FEE2E2', '#FFEDD5', '#EF4444'),
 ('oceano', 'Oceano', '#CFFAFE', '#E0F2FE', '#0891B2'),
 ('pandinha', 'Pandinha Bailarina', '#FCE7F3', '#FFE4E6', '#DB2777'),
 ('games', 'Games', '#E0E7FF', '#EDE9FE', '#6366F1'),
 ('flores', 'Jardim', '#FCE7F3', '#FEF9C3', '#DB2777'),
 ('robos', 'Robôs', '#E2E8F0', '#CFFAFE', '#0D9488'),
 ('arcoiris', 'Arco-íris', '#FEF9C3', '#FCE7F3', '#F59E0B'),
 ('unicornio', 'Unicórnio', '#F5E9FF', '#FFE4F3', '#A855F7'),
]
