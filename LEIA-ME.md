# Site das etiquetas (Etiquê)

Site estático (HTML, CSS e JS puros). Sem servidor, sem banco, sem cookies.

## Como mudar textos, preço, WhatsApp e domínio
Abra `build.py` e edite o bloco "Edite aqui" no topo:
`BRAND`, `SLOGAN`, `WA` (WhatsApp com 55 + DDD), `PRICE`, `QTY`, `SITE_URL`.
Depois rode `python3 build.py` para regenerar as páginas (`index.html`, `temas.html` etc.).
As ilustrações dos temas ficam em `src/icons.py`.

## Publicar de graça
**GitHub Pages:** crie um repositório público, envie estes arquivos, vá em Settings > Pages,
escolha a branch `main` e a pasta `/ (root)`. Em "Custom domain" informe o subdomínio.
**Cloudflare Pages:** Workers e Pages > Criar > Pages > conectar ao GitHub. Build command vazio,
pasta de saída `/`.

## Subdomínio no Registro.br
Crie um registro CNAME (por exemplo `etiquetas`) apontando para o endereço que a hospedagem indicar
(GitHub Pages: `SEU-USUARIO.github.io`).

## Antes de publicar
- Confirmar o número do WhatsApp, o preço e a quantidade de etiquetas.
- Revisar `privacidade.html` (completar os dados de quem atende).
- Testar os links do WhatsApp e a prévia no celular.

## Pixel da Meta
No topo do `build.py`, preencha `PIXEL_ID` (só números) e, se quiser, `DOMAIN_VERIFY` (código de verificação de domínio da Meta).
Rode `python3 build.py`, e a cada mudança de CSS ou JS altere também `ASSET_V`. Com `PIXEL_ID` vazio, o pixel e o aviso de cookies ficam desligados.
Eventos: PageView, ViewContent (tema escolhido na prévia) e Contact (clique no WhatsApp). O pixel só carrega depois que a pessoa aceita os cookies.
