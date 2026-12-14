# Caio dos Reis Aguiar · Portfólio

Portfólio estático de energia, dados, programação e processos. O site publicado reúne a página inicial e quatro páginas de projeto. A versão completa foi promovida à raiz após aprovação de Caio. A galeria anterior permanece no histórico Git, no commit `69e7017`.

## Abrir a prévia

No Windows, abra **Abrir-previa.cmd**. O iniciador usa o Python disponível, abre o navegador e mantém uma janela com o servidor local. Feche essa janela ou pressione Ctrl+C para encerrar. O endereço preferencial é `http://127.0.0.1:8765/`. Se a porta estiver ocupada, o iniciador escolhe outra e abre o endereço correto. O servidor escuta somente neste computador.

Alternativamente, na raiz do repositório:

```text
python -X utf8 tools/preview.py
```

Não é necessário Node, npm ou instalar dependências para abrir o site. Use o servidor local, pois links para diretórios não funcionam da mesma forma ao abrir arquivos HTML diretamente.

## Páginas e arquivos editáveis

| Conteúdo | Local |
| --- | --- |
| Início | `index.html` |
| TCC de IA e fotovoltaica | `projetos/tcc/index.html` |
| Processos e Odoo / Amara | `projetos/odoo/index.html` |
| Artigo e simulador de tarifas e baterias | `projetos/baterias/index.html` |
| Estrutura do simulador e tabela de cenários | `content/baterias.html`, `content/baterias-cenarios.json` |
| Planejamento energético do Suriname | `projetos/suriname/index.html` |
| Página inicial e caso Suriname | `content/home.html`, `content/suriname.html` |
| Fonte editorial e estrutura comum das páginas | `tools/build.py` |
| Texto autoral do artigo, sem dados do formulário | `content/artigo.md` |
| Texto e diagramas dos dois projetos da Amara | `content/amara.html` |
| Identidade visual e responsividade | `assets/site.css` |
| Tema inicial | `assets/theme.js` |
| Navegação e demonstrações | `assets/site.js` |
| Modelo puro com média tarifária fixa | `assets/bess.js` |
| Controles, esquema de energia, CSV e compartilhamento | `assets/calculator.js` |
| Estilos do simulador integrados aos dois temas | `assets/batteries.css` |

Edite a estrutura comum em `tools/build.py`, o caso Amara em `content/amara.html` e o artigo em `content/artigo.md`. Gere os HTMLs com `python -X utf8 tools/build.py` e revise o diff. Os arquivos HTML gerados são versionados: o GitHub Pages apenas os serve, sem executar Python. Não edite só o HTML gerado, pois uma geração posterior sobrescreveria essa alteração.

O site funciona em sua raiz e em uma subpasta de prévia. As rotas possuem arquivos `index.html`, permitindo abertura direta e recarga sem fallback de aplicação. As fontes são locais. O site não depende de APIs, analytics ou cadastro.

## Simulador e manutenção

A metodologia, os limites e a verificação estão em [METODOLOGIA-E-TESTES.md](METODOLOGIA-E-TESTES.md). A referência Copel é experimental. As metas de retorno são hipóteses com média aritmética fixa, não ofertas tarifárias ou recomendações de investimento. A revisão de dezembro substitui o modelo avançado antigo por quatro controles e premissas fixas, sem VPL ou curva linear de saldo.

Para atualizar uma referência: confirme fonte, edição, composição dos preços e data. Atualize `assets/bess.js`, `content/baterias.html`, `content/baterias-cenarios.json` e o artigo quando pertinente. O gerador monta a tabela a partir do JSON. Recalcule de forma independente antes de ajustar os testes. Não compare preços com bases tributárias diferentes como se fossem equivalentes. A soma dos extremos é fixa nesta análise, não a receita da distribuidora.

## Verificações

`tests/interface.html` executa os testes puros do modelo no navegador. `tests/test_site.py` executa verificações de layout, navegação e interação com Playwright Python e um navegador Chromium já instalado. O script não instala ferramentas:

```text
python -X utf8 tests/test_site.py --browser "EXECUTAVEL_DO_NAVEGADOR" --artifacts "../qa-portfolio"
```

Os artefatos devem ficar fora do repositório. As capturas de QA, o relatório detalhado, a matriz de evidências e os documentos de preparação ficaram privados. O resultado executado e os limites estão documentados em [METODOLOGIA-E-TESTES.md](METODOLOGIA-E-TESTES.md).

## Publicar depois da aprovação

A versão inicial foi preparada em `portfolio-final` e integrada à `main` após aprovação. Novas alterações podem ser desenvolvidas em branches próprias, revisadas e então integradas à `main`. O Pages existente está configurado para servir a raiz da `main`.

Antes de enviar, confira `git status`, autoria, diff e arquivos selecionados. Adicione explicitamente apenas os arquivos públicos revisados. Preserve a autoria já configurada e o e-mail noreply. Não use adição indiscriminada da pasta de planejamento.

Se for necessária uma prévia pública antes da promoção, sirva uma cópia dos arquivos estáticos sob uma subpasta, gerada da mesma revisão. Após a promoção, remova essa cópia para evitar divergência. Atualize a URL absoluta da imagem Open Graph caso a prévia pública precise de uma imagem própria antes da promoção.

Após a publicação autorizada, confira a execução do Pages e abra as cinco rotas no endereço público. A validação local não substitui a confirmação desse deploy.

## Conteúdo publicável

Este repositório contém a apresentação sanitizada, o artigo autoral, figuras selecionadas do TCC, fontes com licenças, código novo das demonstrações, cálculos, testes e documentação. Não contém código corporativo, registros do aplicativo real, credenciais, links de edição com chave, extratos privados ou o PDF acadêmico completo.

A demonstração Odoo usa informações fictícias e funciona de forma independente dos sistemas reais. Os gráficos do Suriname apresentam resultados preliminares da revisão de 29/11/2026, com as premissas descritas no caso. A antiga rota de dieta redireciona para o Suriname. [Fontes e direitos dos ativos](assets/FONTES-E-REFERENCIAS.md).
