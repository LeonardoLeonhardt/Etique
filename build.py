import sys, json, urllib.parse, os, html, re
sys.path.insert(0, 'src')
from icons import ICONS, THEMES, star

# ---- Edite aqui ----------------------------------------------------------
BRAND = 'Etiquê'
SLOGAN = 'Pequenos detalhes, tudo identificado!'
WA = '5554996956898'          # WhatsApp com país e DDD, só dígitos
PRICE = 'R$ 14,90'            # preço do kit
QTY = 80                      # etiquetas por kit
SITE_URL = 'https://etique.vlumistudio.com.br'
PIXEL_ID = ''                 # ID do pixel da Meta (só números). Vazio = pixel e aviso de cookies desligados
DOMAIN_VERIFY = ''            # código de verificação de domínio da Meta (opcional)
ASSET_V = '20261227zq'         # mude este valor a cada alteração de CSS/JS, para o celular não usar arquivo antigo
# --------------------------------------------------------------------------

WA_PATH = 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z'
WAI = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{WA_PATH}"/></svg>'
TH = {t[0]: t for t in THEMES}
CAT = {'gatinhos': 'f', 'princesas': 'f', 'pop': 'f', 'escola2': 'f', 'pandinha': 'f', 'unicornio': 'f', 'flores': 'f',
       'escola': 'm', 'exploradores': 'm', 'espaco': 'm', 'futebol': 'm', 'dinossauros': 'm', 'carros': 'm', 'games': 'm', 'robos': 'm',
       'fazendinha': 'u', 'oceano': 'u', 'arcoiris': 'u'}
NCAT = {k: sum(1 for t in THEMES if CAT.get(t[0], 'u') == k) for k in 'fmu'}
def cat(i): return CAT.get(i, 'u')
def tabs():
    return (f'<div class="cat-tabs" role="group" aria-label="Filtrar temas">'
            f'<button type="button" data-c="" aria-pressed="true">Todos ({len(THEMES)})</button>'
            f'<button type="button" data-c="f" aria-pressed="false">Meninas ({NCAT["f"]})</button>'
            f'<button type="button" data-c="m" aria-pressed="false">Meninos ({NCAT["m"]})</button>'
            f'<button type="button" data-c="u" aria-pressed="false">Para todos ({NCAT["u"]})</button></div>')

def wa(msg='Oi! Quero fazer etiquetas escolares personalizadas.'):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(msg)

def scan_art():
    """Procura as artes em assets/temas/<tema>/ : hero.*, icone.* e a1.*, a2.*, ..."""
    out = {}
    for tid, *_ in THEMES:
        d = os.path.join('assets', 'temas', tid)
        files = sorted(os.listdir(d)) if os.path.isdir(d) else []
        ok = [f for f in files if f.lower().endswith(('.png', '.webp', '.jpg', '.jpeg', '.svg'))]
        pick = lambda stem: next((f for f in ok if f.lower().startswith(stem + '.')), '')
        out[tid] = {'hero': pick('hero'), 'icone': pick('icone'),
                    'arts': [f for f in ok if re.match(r'^a\d+\.', f.lower())]}
    return out
ART = scan_art()
ART['personalizado'] = {'hero': '', 'icone': '', 'arts': []}
PERS = ('personalizado', 'Personalizado', '#EDE9FE', '#FCE7F3', '#8B5CF6')

def tico(tid, cls=''):
    """Ícone do tema: usa assets/temas/<tema>/icone.* se existir; senão a ilustração provisória."""
    f = ART[tid]['icone']
    if f:
        return f'<img class="{cls}" src="assets/temas/{tid}/{f}" alt="" loading="lazy">'
    return f'<svg class="{cls}" viewBox="0 0 100 100" aria-hidden="true"><use href="#t-{tid}"/></svg>'

def sprite():
    s = ''.join(f'<symbol id="t-{i}" viewBox="0 0 100 100">{ICONS[i]}</symbol>' for i, *_ in THEMES)
    s += ('<symbol id="t-personalizado" viewBox="0 0 100 100"><circle cx="50" cy="38" r="20" fill="#fff3c4" stroke="#ffc83d" stroke-width="5"/>'
          '<path d="M14 92c4-21 19-30 36-30s32 9 36 30z" fill="#ffe1ea" stroke="#ff6b8a" stroke-width="5" stroke-linejoin="round"/>'
          '<path d="M80 8l3.400 8.600 8.600 3.400-8.600 3.400L80 32l-3.400-8.600-8.600-3.400 8.600-3.400z" fill="#27cfa0"/></symbol>')
    s += ('<symbol id="d-heart" viewBox="0 0 24 24"><path fill="currentColor" d="M12 21s-8-5.2-8-11a4.6 4.6 0 0 1 8-3 4.6 4.6 0 0 1 8 3c0 5.800-8 11-8 11z"/></symbol>'
          '<symbol id="d-star" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2.500l2.900 6 6.600.9-4.800 4.600 1.200 6.500L12 17.400l-5.900 3.100 1.200-6.500L2.500 9.400l6.600-.9z"/></symbol>'
          '<symbol id="d-paw" viewBox="0 0 24 24"><g fill="currentColor"><ellipse cx="12" cy="16" rx="5" ry="4"/><ellipse cx="5.500" cy="10.500" rx="2" ry="2.600"/><ellipse cx="9.500" cy="6.500" rx="2" ry="2.700"/><ellipse cx="14.500" cy="6.500" rx="2" ry="2.700"/><ellipse cx="18.500" cy="10.500" rx="2" ry="2.600"/></g></symbol>')
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{s}</defs></svg>'

def etq(tid, name, cls='', size=None):
    _, n, a, b, c = TH[tid]
    st = f'--a:{a};--b:{b};--c:{c}' + (f';font-size:{size}px' if size else '')
    return f'<div class="etq {cls}" style="{st}"><svg class="ic" viewBox="0 0 100 100" aria-hidden="true"><use href="#t-{tid}"/></svg><span class="nm">{html.escape(name)}</span></div>'

LOGO = '<img class="logo-img" src="assets/logo.png" alt="" width="161" height="54">'

NAV = [('index.html', 'Início'), ('temas.html', 'Temas'), ('como-funciona.html', 'Como funciona'), ('duvidas.html', 'Dúvidas'), ('contato.html', 'Contato')]

def page(fname, title, desc, body, og=True, extra_head=''):
    nav = ''.join(f'<a href="{h}"{" class=on aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    cfg = json.dumps({'wa': WA, 'pixel': PIXEL_ID, 'themes': [{'id': i, 'n': n, 'a': a, 'b': b, 'c': c, 'cat': cat(i), **ART[i]} for i, n, a, b, c in THEMES + [PERS]]}, ensure_ascii=False)
    full_title = f'{title} | {BRAND}' if fname != 'index.html' else f'{BRAND}: etiquetas escolares personalizadas com o nome da criança'
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full_title}</title><meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#6d3ff5"><link rel="icon" href="favicon.png" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="canonical" href="{SITE_URL}/{'' if fname == 'index.html' else fname}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(full_title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE_URL}/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{('<meta name="facebook-domain-verification" content="' + DOMAIN_VERIFY + '">') if DOMAIN_VERIFY else ''}
<link rel="preload" href="assets/fonts/baloo-2-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css?v={ASSET_V}">{extra_head}</head><body>
{sprite()}<a class="skip" href="#main">Pular para o conteúdo</a>
<header class="hd"><div class="wrap"><a class="logo" href="index.html" aria-label="{BRAND}, página inicial">{LOGO}</a>
<button class="burger" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><i></i>Menu</button>
<nav class="nav" id="menu" aria-label="Principal">{nav}<a class="btn wa sm" href="{wa()}" target="_blank" rel="noopener">{WAI} Pedir no WhatsApp</a></nav></div></header>
<main id="main">{body}</main>
<footer class="ft"><div class="wrap"><div><a class="logo" href="index.html">{LOGO}</a><p style="margin-top:10px">{SLOGAN}<br>Etiquetas escolares personalizadas com o nome da criança, entregues em PDF pelo WhatsApp.</p></div>
<div><h4>Páginas</h4>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</div>
<div><h4>Fale com a gente</h4><a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a><a href="privacidade.html">Privacidade</a>{COOKIE_LINK if PIXEL_ID else ''}</div></div>
<p class="copy">© {BRAND}. Artes originais, sem personagens de filmes ou desenhos.</p></footer>
<a class="wafab" href="{wa()}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{WAI}</a>
{COOKIE_BANNER if PIXEL_ID else ''}<script>window.SITE={cfg};</script><script src="assets/app.js?v={ASSET_V}" defer></script></body></html>'''

COOKIE_BANNER = '<div class="ck" id="ck" role="dialog" aria-label="Aviso de cookies" hidden><p>Usamos um cookie de medição da Meta para entender quais anúncios funcionam. Isso nunca inclui o nome digitado na prévia. Você pode recusar. <a href="privacidade.html">Saiba mais</a></p><div><button type="button" class="btn sm ghost" id="ck-no">Recusar</button><button type="button" class="btn sm" id="ck-yes">Aceitar</button></div></div>'
COOKIE_LINK = '<a href="#" id="ck-open">Preferências de cookies</a>'

def th_cards(link_index=False):
    out = ''
    pi, pn, pa, pb, pc = PERS
    out += f'<a class="th" href="{"index.html?tema=personalizado#previa" if link_index else "#previa"}" data-tema="{pi}" data-t="{pi}" data-cat="all" style="--a:{pa};--b:{pb};--c:{pc}">{tico(pi)}{pn}</a>'
    for i, n, a, b, c in THEMES:
        href = f'index.html?tema={i}#previa' if link_index else '#previa'
        out += f'<a class="th" href="{href}" data-tema="{i}" data-t="{i}" data-cat="{cat(i)}" style="--a:{a};--b:{b};--c:{c}">{tico(i)}{n}</a>'
    return out

arcs = ''.join(f'<path d="M{20+i*9} 400A{190-i*9} {190-i*9} 0 0 1 {400-i*9-20+9*0} 400" />' for i in range(0))
STAGE = f'''<div class="stage" aria-hidden="true">
<svg class="arc" viewBox="0 0 500 470" preserveAspectRatio="xMidYMid meet"><g fill="none" stroke-linecap="round" stroke-width="22" opacity=".9">
<path d="M40 420A210 210 0 0 1 460 420" stroke="#ff6b8a"/><path d="M68 420A182 182 0 0 1 432 420" stroke="#ffc83d"/><path d="M96 420A154 154 0 0 1 404 420" stroke="#27cfa0"/><path d="M124 420A126 126 0 0 1 376 420" stroke="#1fa5f0"/><path d="M152 420A98 98 0 0 1 348 420" stroke="#6d3ff5"/></g>
{star(70,60,14)}{star(440,40,10,'#1fa5f0')}{star(470,330,12,'#ff6b8a')}{star(30,260,9,'#27cfa0')}<g class="conf"><circle cx="110" cy="150" r="7" fill="#ffc83d"/><circle cx="400" cy="120" r="6" fill="#ff6b8a"/><circle cx="250" cy="30" r="8" fill="#27cfa0"/><circle cx="60" cy="340" r="6" fill="#1fa5f0"/><circle cx="440" cy="250" r="7" fill="#6d3ff5"/><path d="M180 70q10-16 20 0t20 0" stroke="#6d3ff5" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M330 360q10-16 20 0t20 0" stroke="#ff6b8a" stroke-width="5" fill="none" stroke-linecap="round"/></g></svg>
{etq('unicornio','Louise','f1')}{etq('futebol','Theo','f2 sq')}{etq('espaco','Miguel','f3')}{etq('dinossauros','Alice','f4')}{etq('oceano','Davi','f5 sq')}{etq('robos','Lara','f6')}{etq('princesas','Sofia','f7 sq')}</div>'''

def benefits():
    items = [('⭐', '#fff2c7', 'Com o nome', 'Do jeito que a criança ama'), ('⚡', '#d7f3ff', 'Prático', 'Receba o PDF pelo WhatsApp'),
             ('🖨️', '#e8e0ff', 'Imprima', 'Em casa ou na gráfica'), ('🎨', '#d8f8ee', 'Artes originais', 'Coloridas e de alta resolução')]
    return '<div class="strip"><div class="wrap">' + ''.join(f'<div class="ben"><span style="--c:{c}">{e}</span><div><b>{t}</b><small>{s}</small></div></div>' for e, c, t, s in items) + '</div></div>'

LAB = '''<div class="lab" id="lab"><div class="panel">
<label class="t" for="nome">1. Nome da criança</label><input id="nome" type="text" maxlength="16" placeholder="Ex.: Louise" autocomplete="off" style="margin-bottom:18px">
<span class="t" style="display:block;font-weight:800;margin-bottom:8px">2. Tema</span>''' + tabs() + '''<div class="mini-th">''' + ''.join(f'<button type="button" data-t="{i}" data-cat="{"all" if i == "personalizado" else cat(i)}" aria-pressed="false" style="--a:{a};--b:{b};--c:{c}">{tico(i)}{n}</button>' for i, n, a, b, c in [PERS] + THEMES) + f'''</div>

<p id="pers-note" class="note" hidden style="margin:0 0 14px">Escolha <b>Personalizado</b> para usar uma foto, um desenho ou transformar seu filho em personagem. Mande a imagem pelo WhatsApp e mostramos a prévia antes de pagar. <a href="#personalizado">Ver as opções</a></p>
<a id="go" class="btn wa" href="{wa()}" target="_blank" rel="noopener" style="width:100%">{WAI} Quero este kit no WhatsApp</a></div>
<div class="out"><div class="folha" id="folha" aria-live="polite" aria-label="Exemplo de folha de etiquetas"></div><small>Exemplo ilustrativo. A prévia final é enviada pelo WhatsApp antes do pagamento.</small></div></div>'''

STEPS = [('Escolha o tema', 'Veja os temas e escolha o favorito'), ('Envie o nome', 'Mande o nome da criança pelo WhatsApp'), ('Receba a prévia', 'Você vê como as etiquetas vão ficar'),
         ('Aprove e pague', 'Pagamento por Pix, só depois de aprovar'), ('Receba o PDF', 'Imprima em casa ou na gráfica')]
def steps():
    return '<ol class="steps">' + ''.join(f'<li><b>{t}</b><span>{s}</span></li>' for t, s in STEPS) + '</ol>'

FAQ = [
 ('Como eu recebo as etiquetas?', 'Você recebe um arquivo PDF pelo WhatsApp, já com as etiquetas distribuídas na folha, pronto para imprimir em casa ou em uma gráfica.'),
 ('Preciso pagar antes de ver como fica?', 'Não. Primeiro enviamos uma prévia com o nome e o tema escolhidos. O pagamento por Pix só acontece depois de você aprovar.'),
 ('Posso pedir mais de um tema ou mais de um nome?', 'Pode. Conte no WhatsApp quantas crianças e quais temas, e combinamos o melhor kit para a sua família.'),
 ('As artes usam personagens de filmes e desenhos?', 'Não. Todas as nossas artes são originais, para não infringir direitos autorais de ninguém.'),
 ('Em que papel eu imprimo?', 'O ideal é papel adesivo (fosco ou vinil, para jato de tinta ou laser, conforme a sua impressora). Veja as dicas na página Como funciona.'),
 ('Posso usar a foto ou o desenho do meu filho nas etiquetas?', 'Pode. Você manda a imagem pelo WhatsApp e mostramos a prévia antes de pagar. Também criamos um personagem de desenho a partir da foto. Usamos a imagem só para o seu pedido e apagamos depois da entrega. O valor é combinado no WhatsApp.'),
 ('Posso corrigir se o nome estiver errado?', 'Claro. Como a prévia é aprovada por você antes do pagamento, o erro quase nunca acontece. Se houver erro nosso no arquivo final, corrigimos sem custo.'),
]
def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def cta_final(h='Vamos identificar tudo antes das aulas?', p='Escolha o tema e peça pelo WhatsApp. A prévia é por nossa conta.'):
    return f'<section><div class="wrap"><div class="final"><h2>{h}</h2><p>{p}</p><a class="btn wa" href="{wa()}" target="_blank" rel="noopener">{WAI} Pedir meu kit agora</a></div></div></section>'

PRIV_WHERE = { "<h2>Onde isso acontece</h2><p>O atendimento é feito pelo WhatsApp. Este site não grava o que você digita na prévia: ela funciona só no seu navegador.</p><h2>Cookies e anúncios (pixel da Meta)</h2><p>Se você aceitar, usamos o pixel da Meta (Facebook e Instagram) para medir quais anúncios levam pessoas ao site e para mostrar anúncios a quem já visitou. Ele registra páginas visitadas, o tema escolhido e cliques nos botões do WhatsApp, e usa cookies para isso. Nunca enviamos o nome digitado na prévia. Se você recusar, nenhum cookie de medição é criado. Você pode mudar a escolha a qualquer momento em Preferências de cookies, no rodapé do site.</p>" if PIXEL_ID else "<h2>Onde isso acontece</h2><p>O atendimento é feito pelo WhatsApp. Este site não usa cookies de anúncio nem de rastreamento e não grava o que você digita na prévia: ela funciona só no seu navegador.</p>" }
pages = {}

# ---------------- INÍCIO ----------------
pages['index.html'] = page('index.html', '', f'Etiquetas escolares personalizadas com o nome da criança. Escolha o tema, receba a prévia no WhatsApp e imprima em casa. Arquivo para imprimir quantas vezes quiser por {PRICE}.', f'''
<section class="hero"><div class="wrap"><div>
<span class="pill">Volta às aulas</span>
<h1>Etiquetas escolares <em>personalizadas</em> com o nome da criança</h1>
<p class="lead">Escolha o tema, envie o nome e receba o arquivo em PDF pelo WhatsApp, pronto para imprimir em casa ou na gráfica.</p>
<ul class="ticks"><li>Com o nome da criança</li><li>{len(THEMES)} temas para meninos e meninas</li><li>Prévia grátis antes de pagar</li></ul>
<div class="cta"><a class="btn" href="#previa">Montar minha etiqueta</a><a class="btn ghost" href="temas.html">Ver todos os temas</a></div></div>{STAGE}</div></section>
{benefits()}
<section><div class="wrap"><div class="sec-h"><span class="tag">Temas</span><h2>Escolha o tema favorito</h2><p>Artes originais e coloridas, para toda criança encontrar o seu.</p></div>
{tabs()}<div class="themes">{th_cards()}</div></div></section>
<section class="soft" id="previa"><div class="wrap"><div class="sec-h"><span class="tag">Prévia</span><h2>Veja o nome da criança na etiqueta</h2><p>Digite o nome e escolha o tema. É só um exemplo: a prévia final chega pelo WhatsApp.</p></div>{LAB}</div></section>
<section><div class="wrap"><div class="kit"><div><span class="tag">Kit completo</span><h2>Imprima <span>quantas vezes quiser</span></h2>
<ul class="ticks"><li>Arquivo seu para sempre: reimprima sempre que precisar</li><li>Vários tamanhos na mesma folha</li><li>Para livros, cadernos, estojos, lancheiras e garrafas</li><li>Arquivo PDF em alta qualidade</li></ul>
<div class="price"><b>{PRICE}</b><small>por kit, pagamento por Pix</small></div><br>
<a class="btn wa" id="kitwa" href="{wa(f'Oi! Quero o kit de etiquetas escolares.')}" target="_blank" rel="noopener">{WAI} Pedir meu kit agora</a></div>
<div class="kit-prev"><div class="folha" id="folha2" aria-hidden="true"></div><small id="kitcap">Sua prévia</small><a class="ghost-link" href="#previa">Mudar nome ou tema</a></div></div></div></section>
<section class="soft" id="personalizado"><div class="wrap"><div class="sec-h"><span class="tag">Personalizado</span><h2>Quer algo só seu? Personalize do seu jeito</h2><p>Além dos temas prontos, você pode criar etiquetas únicas. Fale com a gente pelo WhatsApp.</p></div>
<div class="cols two">
<div class="box custom"><svg class="ci" viewBox="0 0 48 48" aria-hidden="true"><rect x="5" y="11" width="38" height="28" rx="7" fill="#e0f2fe" stroke="#1fa5f0" stroke-width="3"/><circle cx="24" cy="25" r="8" fill="#fff" stroke="#1fa5f0" stroke-width="3"/><path d="M17 11l3-5h8l3 5" fill="none" stroke="#1fa5f0" stroke-width="3" stroke-linejoin="round"/></svg>
<h3>Personalize com a imagem que quiser</h3><p>Mande uma foto, o desenho que seu filho fez, o bichinho de estimação ou uma ilustração sua. Colocamos a imagem nas etiquetas, junto com o nome e as cores que combinam.</p>
<ul class="ticks"><li>Foto, desenho ou imagem da sua escolha</li><li>Você aprova a prévia antes de pagar</li><li>Valor combinado no WhatsApp</li></ul>
<p style="margin-top:16px"><a class="btn wa" href="{wa('Oi! Quero etiquetas personalizadas com uma imagem que eu escolher.')}" target="_blank" rel="noopener">{WAI} Quero com a minha imagem</a></p></div>
<div class="box custom"><svg class="ci" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="19" r="10" fill="#fff3c4" stroke="#ffc83d" stroke-width="3"/><path d="M7 43c2-10 9-14 17-14s15 4 17 14" fill="#ffe1ea" stroke="#ff6b8a" stroke-width="3" stroke-linecap="round"/><path d="M38 5l1.6 4 4 1.6-4 1.6L38 16l-1.6-3.8-4-1.6 4-1.6z" fill="#27cfa0"/></svg>
<h3>Seu filho vira um personagem</h3><p>A partir de uma foto, criamos um personagem de desenho com a cara dele: cabelo, cor de pele e estilo. Ele estampa as etiquetas, com o nome e o tema que a criança mais gosta.</p>
<ul class="ticks"><li>Personagem original, feito só para a sua criança</li><li>Você aprova o personagem antes de pagar</li><li>Valor combinado no WhatsApp</li></ul>
<p style="margin-top:16px"><a class="btn wa" href="{wa('Oi! Quero que meu filho(a) vire um personagem nas etiquetas.')}" target="_blank" rel="noopener">{WAI} Quero o personagem</a></p></div>
</div>
<p class="note" style="margin-top:18px;text-align:center">Pedimos que a foto seja enviada por um adulto responsável. Usamos a imagem só para o seu pedido e apagamos depois da entrega. <a href="privacidade.html">Saiba mais</a>.</p></div></section>
<section><div class="wrap"><div class="sec-h"><span class="tag">Como funciona</span><h2>É simples, rápido e 100% online</h2></div>{steps()}</div></section>
<section><div class="wrap"><div class="sec-h"><span class="tag">Dúvidas</span><h2>Perguntas frequentes</h2></div>{faq(FAQ[:4])}<p style="text-align:center;margin-top:20px"><a class="btn ghost sm" href="duvidas.html">Ver todas as dúvidas</a></p></div></section>
{cta_final()}''')

# ---------------- TEMAS ----------------
cards = f'<div class="box" data-cat="all" style="background:linear-gradient(150deg,#ede9fe,#fce7f3);border:0;text-align:center">{tico("personalizado","tc")}<h3 style="margin:6px 0 12px">Personalizado</h3><p>Com a imagem que você quiser, ou o seu filho vira um personagem.</p><p style="margin-top:14px"><a class="btn sm" href="index.html?tema=personalizado#previa">Ver como fica</a></p></div>'
for i, n, a, b, c in THEMES:
    cards += f'<div class="box" data-cat="{cat(i)}" style="background:linear-gradient(150deg,{a},{b});border:0;text-align:center">{tico(i,"tc")}<h3 style="margin:6px 0 12px">{n}</h3>{etq(i,"Nome","mini")}<p style="margin-top:14px"><a class="btn sm" href="index.html?tema={i}#previa">Ver com o nome da criança</a></p></div>'
pages['temas.html'] = page('temas.html', 'Temas', f'Veja os {len(THEMES)} temas de etiquetas escolares: unicórnio, dinossauros, futebol, espaço, games, oceano e mais. Artes originais para meninos e meninas.', f'''
<section class="page-h"><div class="wrap"><span class="tag">Temas</span><h1>{len(THEMES)} temas para toda criança</h1><p>Artes originais, coloridas e pensadas para meninos e meninas. Toque em um tema para ver o nome da criança nele.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><p class="cat-count"><b>{NCAT['f']}</b> para meninas · <b>{NCAT['m']}</b> para meninos · <b>{NCAT['u']}</b> para todos</p>{tabs()}<div class="cols" style="grid-template-columns:repeat(auto-fill,minmax(250px,1fr))">{cards}</div>
<div class="box" style="margin-top:22px;text-align:center"><h3>Não achou o tema que queria?</h3><p>Conte no WhatsApp qual a ideia, e vemos o que dá para criar. Só não fazemos personagens de filmes e desenhos, que têm direitos autorais.</p><p style="margin-top:14px"><a class="btn wa sm" href="{wa('Oi! Gostaria de sugerir um tema de etiquetas.')}" target="_blank" rel="noopener">{WAI} Sugerir um tema</a></p></div></div></section>
{cta_final()}''')

# ---------------- COMO FUNCIONA ----------------
pages['como-funciona.html'] = page('como-funciona.html', 'Como funciona', 'Veja como pedir suas etiquetas escolares personalizadas pelo WhatsApp e como imprimir o PDF em casa ou na gráfica.', f'''
<section class="page-h"><div class="wrap"><span class="tag">Passo a passo</span><h1>Como funciona</h1><p>Do pedido à etiqueta colada no caderno, tudo pelo WhatsApp.</p></div></section>
<section style="padding-top:20px"><div class="wrap">{steps()}
<div class="sec-h" style="margin-top:64px"><span class="tag">Imprimindo</span><h2>Como imprimir o seu PDF</h2></div>
<div class="cols"><div class="box"><h3>1. Papel certo</h3><ul><li>Papel adesivo fosco ou vinil, de acordo com a sua impressora (jato de tinta ou laser).</li><li>Para garrafas e lancheiras, prefira vinil adesivo, que resiste melhor à umidade.</li></ul></div>
<div class="box"><h3>2. Tamanho real</h3><ul><li>Imprima em 100%, sem “ajustar à página”.</li><li>Use a qualidade alta de impressão.</li><li>Faça um teste em papel comum antes.</li></ul></div>
<div class="box"><h3>3. Recorte e cole</h3><ul><li>Recorte com tesoura ou estilete e régua.</li><li>Para durar mais, cubra com filme adesivo transparente.</li><li>Cole em superfície limpa e seca.</li></ul></div>
<div class="box"><h3>Sem impressora?</h3><p>Leve o PDF a uma papelaria ou gráfica rápida e peça impressão em papel adesivo. É rápido e barato.</p></div></div>
<p class="note" style="margin-top:22px">Dica: lavar na mão, sem esfregar a etiqueta, ajuda a manter a cor por mais tempo. A durabilidade depende do papel e da tinta usados na impressão.</p></div></section>
{cta_final()}''')

# ---------------- DÚVIDAS ----------------
FAQ2 = FAQ + [
 ('Como faço o pagamento?', 'Por Pix, depois que você aprova a prévia. Enviamos a chave pelo WhatsApp.'),
 ('Qual o prazo?', 'Depois do pagamento, o PDF é enviado pelo WhatsApp. Combinamos o prazo no atendimento.'),
 ('Pode devolver?', 'Como o arquivo é feito com o nome da criança, não há devolução depois da aprovação da prévia. Se houver erro nosso, corrigimos.'),
 ('Quais dados vocês pedem?', 'Só o nome (ou apelido) que vai na etiqueta e o tema. Não pedimos fotos nem dados de documento.'),
]
pages['duvidas.html'] = page('duvidas.html', 'Dúvidas', 'Perguntas frequentes sobre as etiquetas escolares personalizadas: pagamento, prazo, impressão, papel e dados.', f'''
<section class="page-h"><div class="wrap"><span class="tag">Dúvidas</span><h1>Perguntas frequentes</h1><p>Não achou a sua pergunta? Chame no WhatsApp.</p></div></section>
<section style="padding-top:20px"><div class="wrap">{faq(FAQ2)}</div></section>{cta_final('Ficou com alguma dúvida?', 'Fale com a gente pelo WhatsApp. Respondemos com carinho.')}''')

# ---------------- CONTATO ----------------
pages['contato.html'] = page('contato.html', 'Contato', 'Fale com a gente pelo WhatsApp para pedir suas etiquetas escolares personalizadas.', f'''
<section class="page-h"><div class="wrap"><span class="tag">Contato</span><h1>Vamos conversar?</h1><p>O atendimento e os pedidos são feitos pelo WhatsApp.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="final" style="max-width:640px;margin:auto"><h2>Chame no WhatsApp</h2><p>Conte o nome da criança e o tema que ela ama. Enviamos a prévia sem compromisso.</p><a class="btn wa" href="{wa()}" target="_blank" rel="noopener">{WAI} Abrir o WhatsApp</a></div></div></section>''')

# ---------------- PRIVACIDADE ----------------
pages['privacidade.html'] = page('privacidade.html', 'Privacidade', 'Como a Etiquê trata os dados usados para criar etiquetas escolares personalizadas.', f'''
<section class="page-h"><div class="wrap"><span class="tag">LGPD</span><h1>Política de privacidade</h1></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="prose">
<p class="note">Texto-base para revisão antes de publicar: preencha os dados de quem atende (nome ou razão social e contato).</p>
<h2>Quais dados usamos</h2><p>Para criar as etiquetas, usamos apenas o nome (ou apelido) que você escolhe colocar nelas e o tema desejado. Nos temas prontos, não pedimos fotos, documentos nem outras informações da criança. Se você escolher uma opção personalizada (etiquetas com a foto ou o desenho da criança, ou um personagem criado a partir da foto), vamos receber essa imagem, e só com a sua autorização.</p>
<h2>Para que usamos</h2><p>Somente para criar e entregar o arquivo de etiquetas que você pediu e para falar com você sobre o pedido.</p>
{PRIV_WHERE}
<h2>Por quanto tempo guardamos</h2><p>Guardamos os dados do pedido apenas pelo tempo necessário para entregar e para corrigir eventuais erros. As fotos e imagens enviadas nos pedidos personalizados são usadas só para esse pedido e apagadas depois da entrega. Não as usamos em anúncios, no site nem em portfólio sem a sua autorização por escrito. Você pode pedir a exclusão a qualquer momento pelo WhatsApp.</p>
<h2>Crianças</h2><p>Os pedidos devem ser feitos por um adulto responsável pela criança ou com a autorização dos pais ou responsáveis.</p>
<h2>Seus direitos</h2><p>Você pode pedir acesso, correção ou exclusão dos seus dados, conforme a Lei Geral de Proteção de Dados (LGPD), chamando no WhatsApp.</p>
</div></div></section>''')

os.makedirs('dist', exist_ok=True)
for f, h in pages.items():
    open(f, 'w').write(h)
print('ok', list(pages))
