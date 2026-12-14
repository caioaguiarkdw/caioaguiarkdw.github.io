"""Gera cinco páginas estáticas. Python 3, sem dependências ou acesso à rede."""
from pathlib import Path
import html
import re
import json
import hashlib

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = [('suriname', 'Planejamento energético'), ('tcc', 'IA e fotovoltaica'), ('baterias', 'Armazenamento e tarifas'), ('odoo', 'Automação e compras')]
LINKEDIN = 'https://www.linkedin.com/in/caio-aguiar-01919a236/'
GITHUB = 'https://github.com/caioaguiarkdw'

def page(slug, title, description, body, index=()):
    prefix = '../../' if slug else './'
    nav = f'<a href="{prefix}" '+('aria-current="page"' if not slug else '')+'>Início</a>'
    for key, label in PROJECTS:
        current = 'aria-current="page"' if key == slug else ''
        nav += f'<a href="{prefix}projetos/{key}/" {current}>{label}</a>'
    theme = '<button class="theme-button" data-theme-toggle type="button"><span>Tema claro</span><b aria-hidden="true">◐</b></button>'
    meta_title = f'{title} | Caio Aguiar' if slug else 'Caio Aguiar | Planejamento energético e dados'
    content = body.replace('@ROOT@', prefix)
    battery_assets = ''
    if slug == 'baterias':
        def versioned(asset):
            digest = hashlib.sha256((ROOT / asset).read_bytes()).hexdigest()[:12]
            return prefix + asset + '?v=' + digest
        battery_assets = f'<link rel="stylesheet" href="{versioned("assets/batteries.css")}"><script src="{versioned("assets/bess.js")}" defer></script><script src="{versioned("assets/calculator.js")}" defer></script>'
    if index:
        links = ''.join(f'<a href="#{key}">{label}</a>' for key, label in index)
        intro, sections = content.split('<!-- CASE -->')
        content = intro+f'<div class="case-grid"><nav class="case-index" aria-label="Nesta página"><strong>NESTA PÁGINA</strong>{links}</nav><div class="case-content">'+sections+'</div></div>'
    return f'''<!doctype html>
<html lang="pt-BR" data-theme="escuro"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#111410"><meta name="description" content="{html.escape(description)}">
<title>{meta_title}</title><meta property="og:title" content="{meta_title}"><meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<meta property="og:image" content="https://caioaguiarkdw.github.io/assets/images/compartilhar.png">
<meta property="og:image:alt" content="Caio dos Reis Aguiar. Energia, dados, programação e processos.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<script src="{prefix}assets/theme.js"></script><link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/site.js" defer></script>
{battery_assets}
</head><body><a class="skip-link" href="#main">Ir para o conteúdo</a>
<div class="mobile-header"><a class="brand" href="{prefix}" aria-label="Caio Aguiar, início"><span class="brand-mark">CA.</span><strong>Caio Aguiar</strong></a><div class="mobile-actions">{theme}<button id="menu-toggle" class="icon-button" aria-controls="navigation" aria-expanded="false" aria-label="Abrir navegação">☰</button></div></div>
<div class="site-shell"><aside id="navigation" class="sidebar"><a class="brand" href="{prefix}"><span class="brand-mark">CA.</span><span><strong>Caio Aguiar</strong><small>ENERGIA · DADOS · PROCESSOS</small></span></a>
<button id="nav-close" class="button small" type="button">Fechar navegação</button>
<p class="sidebar-summary">Planejamento energético, análise de dados e automação.</p><nav class="sidebar-nav" aria-label="Principal">{nav}</nav>
<div class="sidebar-foot"><p>Engenharia de Energia pela UnB</p><div class="sidebar-links"><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></div>{theme}</div></aside>
<button class="nav-scrim" tabindex="-1" aria-label="Fechar navegação"></button>
<main id="main" class="site-main" tabindex="-1"><div class="content"><div class="topline"><p class="eyebrow dot">Portfólio / {title if slug else 'Caio dos Reis Aguiar'}</p></div>{content}
<footer class="footer"><span>Caio dos Reis Aguiar · Portfólio profissional</span><nav aria-label="Rodapé"><a href="{prefix}">Início</a><a href="mailto:caioaguiarkdw@gmail.com">E-mail</a><a href="{GITHUB}/caioaguiarkdw.github.io">Código do site</a></nav></footer></div></main></div>
<p id="announcement" class="sr-only" role="status" aria-live="polite"></p></body></html>'''

def hero(category, title, lead, role, nature, evidence):
    return f'''<header class="project-hero"><div class="breadcrumbs"><a href="@ROOT@">Início</a> / {category}</div><h1>{title}</h1><p class="lead">{lead}</p><dl class="project-meta"><div><dt>Participação</dt><dd>{role}</dd></div><div><dt>Natureza</dt><dd>{nature}</dd></div><div><dt>Evidência pública</dt><dd>{evidence}</dd></div></dl></header><!-- CASE -->'''

def section(key, label, title, text):
    return f'<section class="case-section" id="{key}"><p class="eyebrow">{label}</p><h2>{title}</h2>{text}</section>'

def next_project(slug, title):
    return f'<a class="next-project" href="@ROOT@projetos/{slug}/"><span><small>Continue explorando</small><strong>{title}</strong></span><span aria-hidden="true">↗</span></a>'

home = (ROOT / 'content/home.html').read_text(encoding='utf-8')
suriname = (ROOT / 'content/suriname.html').read_text(encoding='utf-8')

tcc = hero('IA e fotovoltaica', 'Classificação de condições de módulos fotovoltaicos.', 'Comparação de representações de curvas corrente-tensão e classificadores para reconhecer cinco condições operacionais. Avaliação por unidade experimental com o protocolo Leave One Curve Out (LOCO).', 'Tratamento de dados, comparação de modelos e análise', 'TCC com dados experimentais', '190 unidades experimentais · 36 configurações')
tcc += section('problema', '01 / Problema físico', 'Da medição à condição de operação.', '<p>Uma curva corrente-tensão, ou I-V, descreve a resposta elétrica de um módulo fotovoltaico. Mudanças na condição de operação alteram essa assinatura. O desafio é reconhecer padrões sem confundir observações semelhantes da mesma unidade experimental com evidência independente.</p><p>O trabalho usa uma campanha previamente adquirida e rotulada. Minha participação está no tratamento dos dados, na escolha das representações, na comparação dos modelos e na interpretação dos resultados.</p><div class="stats"><div class="stat"><strong>190</strong><span>unidades experimentais</span></div><div class="stat"><strong>36</strong><span>configurações de entrada</span></div><div class="stat"><strong>5</strong><span>classes operacionais</span></div></div><div class="callout"><strong>O que compõe o conjunto</strong><p>154 curvas completas e 36 registros pontuais de máxima potência. São 13.896 registros na referência de novembro de 2026. As classes são limpo, poeira, danificado, sombreamento central e sombreamento lateral. O suporte é desigual: a classe danificado reúne uma curva completa e 36 registros pontuais de máxima potência.</p></div>')
tcc += section('metodo', '02 / Método', 'A validação começa na organização dos dados.', '<div class="method-list"><div class="method-step"><span>01</span><div><strong>Preservar a origem das observações</strong><p>Cada ponto mantém sua unidade experimental para que a divisão dos dados respeite o agrupamento.</p></div></div><div class="method-step"><span>02</span><div><strong>Comparar representações</strong><p>As 36 configurações, identificadas por BT, combinam escolhas de preparação e representação da informação elétrica.</p></div></div><div class="method-step"><span>03</span><div><strong>Avaliar famílias de modelos</strong><p>A comparação inclui métodos estatísticos e modelos baseados em árvores, como XGBoost, avaliados dentro de protocolos definidos.</p></div></div><div class="method-step"><span>04</span><div><strong>Validar por unidade experimental</strong><p>No protocolo LOCO, do inglês Leave One Curve Out, uma unidade inteira é reservada para teste. Pontos dessa unidade não entram no treinamento correspondente.</p></div></div></div>')
tcc += section('figuras', '03 / Exploração visual', 'Duas formas de olhar o experimento.', '''<p>As curvas mostram o sinal físico. O cubo organiza o espaço de configurações comparadas. As imagens preservam as cores e as proporções das figuras acadêmicas.</p><div class="figure-switcher"><div class="figure-tabs" role="group" aria-label="Escolher figura"><button data-figure="curvas" aria-pressed="true">Curvas I-V</button><button data-figure="cubo" aria-pressed="false">Configurações</button></div><div data-figure-panel="curvas"><figure class="academic-figure"><img src="@ROOT@assets/images/tcc-curvas-iv.png" alt="Conjunto de curvas de corrente em ampères por tensão em volts, com diferentes respostas elétricas das condições experimentais."><button class="button small" data-zoom="Curvas corrente-tensão">Ampliar figura</button></figure><p class="figure-caption">Curvas I-V do acervo do TCC. A variação na forma das curvas motiva a comparação de representações e classificadores.</p></div><div data-figure-panel="cubo" hidden><figure class="academic-figure"><img src="@ROOT@assets/images/tcc-cubo-configuracoes.png" alt="Cubo de configurações BT do TCC, organizando 36 combinações de representação dos dados nos três eixos de escolha."><button class="button small" data-zoom="Cubo de configurações">Ampliar figura</button></figure><p class="figure-caption">Organização das configurações de entrada. BT identifica uma combinação de escolhas, não uma nova unidade experimental.</p></div></div><noscript><p>A figura das configurações também pode ser aberta <a class="text-link" href="@ROOT@assets/images/tcc-cubo-configuracoes.png">neste link</a>.</p></noscript><dialog id="image-dialog" class="image-dialog" aria-labelledby="image-title"><header><h3 id="image-title">Figura do TCC</h3><button class="button small">Fechar</button></header><img alt=""></dialog>''')
tcc += section('resultados', '04 / Resultado e interpretação', '190 de 190 unidades no protocolo LOCO.', '<p>No recorte final, a configuração BT[2,1,0] com XGBoost XGB17 obteve <strong>190 de 190 unidades classificadas corretamente</strong> no protocolo LOCO. A avaliação por ponto, nesse recorte, registrou 1.108 acertos em 1.114 pontos.</p><p>BT[2,1,0] combina a região de máxima potência com até três pontos de cada lado, irradiância transposta e grandezas brutas. A previsão por unidade é obtida pela média das probabilidades dos pontos disponíveis. As duas contagens respondem a perguntas diferentes. Ele não transforma cada ponto em um novo experimento independente.</p><div class="callout blue"><strong>Alcance da evidência</strong><p>O resultado pertence à seleção e avaliação interna da campanha estudada. Não demonstra 100% de acerto em campo, generalização para outros módulos ou um sistema instalado de monitoramento em tempo real.</p></div><p>O avanço seguinte é testar novas campanhas, módulos e condições de aquisição, mantendo a separação entre treino e teste e examinando erros por classe. Esta página oferece uma síntese pública e exploração das figuras, sem simular diagnósticos.</p>')
tcc += next_project('odoo', 'Processos e automação na equipe Wind')

odoo = (ROOT / 'content/amara.html').read_text(encoding='utf-8')


def article_html():
    source = (ROOT / 'content/artigo.md').read_text(encoding='utf-8')
    main, refs = source.split('## Referências', 1)
    parts = []
    data = json.loads((ROOT / 'content/baterias-cenarios.json').read_text(encoding='utf-8'))
    def br(value, digits=2):
        return f'{value:,.{digits}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    for paragraph in main.strip().split('\n\n'):
        if paragraph.startswith('# '): continue
        if paragraph.strip() == 'Caio dos Reis Aguiar': continue
        if paragraph.startswith('## '):
            parts.append('<h3>'+html.escape(paragraph[3:])+'</h3>')
            continue
        if paragraph.strip() == '<tabela>':
            rows = ''.join('<tr><th scope="row">'+html.escape(s['label'])+'</th><td>'+br(s['low'],5)+' / '+br(s['high'],5)+'</td><td>'+br(s['margin'],3)+'</td><td>R$ '+br(s['daily'])+'</td><td>'+br(s['payback'],2)+' anos</td></tr>' for s in data['scenarios'])
            parts.append('<div class="table-scroll" tabindex="0" role="region" aria-label="Cenários de tarifas com ponto médio fixo"><table><caption>Investimento hipotético de R$ 20 mil, 8 kWh úteis, 252 usos/ano e eficiência de 90%. Copel é referência experimental. As demais linhas são hipóteses, com média fixa e recarga não negativa.</caption><thead><tr><th scope="col">Cenário</th><th scope="col">Recarga / pico (R$/kWh)</th><th scope="col">Margem após perdas (R$/kWh)</th><th scope="col">Economia/uso</th><th scope="col">Retorno simples</th></tr></thead><tbody>'+rows+'</tbody></table></div>')
        else:
            text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(paragraph))
            parts.append('<p>'+text+'</p>')
    links = []
    for block in refs.strip().split('\n\n'):
        match = re.search(r'https://\S+', block)
        if not match: continue
        url = match.group(0)
        label = block[:match.start()].strip().rstrip(':')
        links.append(f'<li><a href="{html.escape(url,quote=True)}">{html.escape(label)}</a></li>')
    return ''.join(parts)+'<h3>Fontes do artigo</h3><ul class="source-list">'+''.join(links)+'</ul>'

batteries = hero('Armazenamento e tarifas', 'Do preço da energia ao retorno da bateria.', 'Simulador de arbitragem tarifária para consumo próprio. Capacidade, consumo e investimento, com tarifas que se afastam preservando o ponto médio. Dados-base, limites físicos e cálculos explícitos.', 'Modelo, programação e artigo autoral', 'Estudo independente e didático', 'Simulação reproduzível e análise de sensibilidade')
batteries = batteries.replace('<header class="project-hero">','<header class="project-hero" id="contexto">',1)
batteries += section('simulador', 'Simulador de tarifas e baterias', 'Rede, bateria e casa.', '<p>Explore a capacidade útil do conjunto e o consumo da casa no horário de ponta. Os preços são hipóteses de sensibilidade, não uma tarifa futura garantida. Frequência de uso e vida útil permanecem nos dados-base.</p><noscript><p>Ative JavaScript para usar os controles. As hipóteses, fórmulas e o artigo continuam disponíveis abaixo.</p></noscript>'+(ROOT/'content/baterias.html').read_text(encoding='utf-8'))
batteries += section('artigo', 'Artigo autoral', 'Tarifas horárias e baterias: o próximo mercado de energia para o consumidor', '<div class="article-meta">Caio dos Reis Aguiar · Revisão de 13/12/2026 · Preparado para reenvio à EnergyC</div><p class="figure-caption">Texto autoral em revisão. A presença no portfólio não implica aprovação ou publicação pela EnergyC. A referência Copel é experimental. As outras linhas da tabela são hipóteses com média fixa, não ofertas tarifárias.</p><div class="prose">'+article_html()+'</div>')
batteries += next_project('odoo', 'Automação comercial e integração de compras')

def build():
    (ROOT / 'index.html').write_text(page('', 'Início', 'Caio dos Reis Aguiar. Engenharia de Energia pela UnB. Planejamento energético, fotovoltaica, armazenamento e automação.', home), encoding='utf-8')
    cases = [
        ('suriname','Planejamento energético','Modelagem de expansão elétrica no Suriname em OSeMOSYS/MUIO. Cenários de renováveis, armazenamento e transmissão. Artigo em processo de submissão.',suriname,[('modelo','Modelo'),('metodo','Método'),('resultados','Resultados'),('artigo','Artigo')]),
        ('tcc','IA e fotovoltaica','Pesquisa sobre classificação de condições de operação de módulos solares, com dados experimentais e validação agrupada.',tcc,[('problema','Problema'),('metodo','Método'),('figuras','Figuras'),('resultados','Resultados')]),
        ('odoo','Automação e compras','Automação comercial com Power Automate e Zendesk e desenvolvimento de módulo Python de compras no Odoo, na equipe Wind da Amara NZero.',odoo,[('contexto','Contexto'),('power-automate','Power Automate / Zendesk'),('odoo','Odoo / Python'),('fluxo','Fluxo interativo'),('entregas','Entregas e continuidade')]),
        ('baterias','Tarifas e baterias','Simulador de tarifas e baterias, com média tarifária fixa, capacidade útil e limites físicos. Artigo autoral sobre armazenamento.',batteries,[('simulador','Simulador'),('metodologia','Modelo e limites'),('artigo','Artigo e fontes')]),
    ]
    for slug, title, desc, content, index in cases:
        folder = ROOT / 'projetos' / slug
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'index.html').write_text(page(slug,title,desc,content,index),encoding='utf-8')
    (ROOT / '404.html').write_text('''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Página não encontrada | Caio Aguiar</title><style>body{background:#111410;color:#edf0e7;font:18px/1.7 system-ui;margin:12vh auto;padding:24px;max-width:620px}a{color:#c7e985}</style><h1>Este endereço não foi encontrado.</h1><p>Os projetos de energia, dados e processos estão na página inicial.</p><a href="https://caioaguiarkdw.github.io/">Abrir o portfólio de Caio Aguiar</a></html>''',encoding='utf-8')
    legacy = ROOT / 'projetos/dieta/index.html'
    legacy.write_text('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="refresh" content="0;url=../suriname/"><title>Projetos de energia | Caio Aguiar</title><p><a href="../suriname/">Abrir o projeto de planejamento energético</a></p></html>', encoding='utf-8')
    print('Cinco páginas e 404 geradas. Fontes e artigo preservados.')

if __name__ == '__main__':
    build()
