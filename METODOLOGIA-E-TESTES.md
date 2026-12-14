# Metodologia e verificação

## Escopo dos casos

O TCC usa a referência metodológica de novembro de 2026: 190 unidades experimentais, compostas por 154 curvas completas e 36 registros pontuais de máxima potência, com 13.896 registros. As cinco classes têm suporte desigual. O recorte XGB17 / BT[2,1,0] registra 190/190 unidades e 1.108/1.114 pontos no protocolo LOCO, com agregação por média das probabilidades. É seleção e avaliação interna, sem demonstrar generalização em campo.

O caso Amara distingue as customizações Odoo/Python da frente Zendesk/Power Automate. A integração completa entre os sistemas aparece como continuidade futura. Os ganhos são qualitativos, sem porcentagens de tempo ou custo. O fluxo público foi reconstruído com dados fictícios.

Na revisão de 18/11/2026, o quadro Miro foi cruzado com a apresentação e o relatório de estágio para dar espaço aos dois projetos. O caso passou a mostrar extração dos memoriais, lançamento de oportunidade e itens, vínculos pelos identificadores e acompanhamento das execuções no Power Automate/Zendesk. Rotinas complementares de hash e exportação paginada são descritas como documentação de desenvolvimento. No Odoo, o foco é a preparação da compra, as referências entre registros e as customizações desenvolvidas. A retirada posterior do Power Automate foi informada pelo autor e não altera a existência da implementação histórica.

O material do Miro não foi incorporado como captura ou exportação ao site. Foram criados diagramas próprios e um exemplo comercial fictício com dois níveis de leitura. Os valores de venda e custo do exemplo representam totais por linha e somam os mesmos valores apresentados no resumo da oferta.

O aplicativo real usa React/TypeScript/Vinext, Cloudflare Workers e D1. O caso descreve regras, snapshots, revisões e rascunho. A demonstração pública funciona em memória e não acessa a aplicação real. As quantidades e referências são fictícias, sem recomendação nutricional.

## Simulador de tarifas e baterias — revisão de dezembro

Arbitragem para consumo próprio, carregando pela rede. Quatro controles: investimento, capacidade útil disponível na saída CA, consumo da casa na ponta e diferença entre os dois preços. Frequência, vida útil e eficiência ficam nos dados-base, sem sliders.

Premissas fixas: 252 usos/ano, horizonte de 15 anos, eficiência de ciclo de 90%, saída de 3 kW e ponta de 3h. A média aritmética dos extremos é R$ 0,92567/kWh. Potência e janela limitam a energia entregue a 9 kWh por uso, além dos limites de capacidade e consumo.

```text
recarga tarifária [R$/kWh] = média [R$/kWh] - diferença [R$/kWh] / 2
pico [R$/kWh] = média [R$/kWh] + diferença [R$/kWh] / 2
energia entregue [kWh/uso] = min(capacidade útil [kWh], consumo [kWh/uso], potência [kW] × janela [h/uso])
energia de recarga [kWh/uso] = energia entregue [kWh/uso] / eficiência [adimensional]
margem [R$/kWh] = pico [R$/kWh] - recarga tarifária [R$/kWh] / eficiência
economia anual [R$/ano] = energia entregue × margem × usos anuais
retorno simples [anos] = investimento [R$] / economia anual positiva [R$/ano]
```

Capacidade útil em CA já representa energia disponível ao consumo. Não se deduz novamente profundidade de descarga ou perda de descarga. O ciclo completo entra na compra necessária à recarga. O esquema rede/bateria/casa mostra essas quantidades, sem substituir o dimensionamento de equipamentos.

A média fixa organiza uma análise de sensibilidade. Não preserva conta média, receita da distribuidora ou média ponderada pelo consumo. Não são aceitas tarifas negativas. O percentual pico acima da recarga é apenas explicativo e fica indefinido quando a recarga é zero.

O modelo atual não calcula VPL, degradação ou manutenção. A economia é constante. O retorno além dos 15 anos é extrapolação teórica e aparece como fora do horizonte, não recuperação dentro dele. Exclui financiamento, tributos adicionais, demanda, parcelas fixas, reposições, créditos solares e serviços à rede. A carga é média na janela, não uma série horária real. O cálculo não garante tarifação estável ou vida útil do equipamento.

## Referências de regressão atuais

Com investimento hipotético de R$ 20 mil e entrega de 8 kWh por uso:

| Cenário | Recarga (R$/kWh) | Pico (R$/kWh) | Retorno simples |
| --- | ---: | ---: | ---: |
| Copel, tabela experimental após julho/2026 | 0,60506 | 1,24628 | 17,283604 anos |
| Hipótese de 10 anos, média fixa | 0,4070257143 | 1,4443142857 | 10 anos |
| Hipótese de 7 anos, média fixa | 0,2056293663 | 1,6457106337 | 7 anos |
| Limite matemático, recarga zero | 0 | 1,85134 | 5,358624 anos |

A economia anual Copel é R$ 1.157,16608. A meta de cinco anos exigiria tarifa de recarga negativa com o investimento de R$ 20 mil e é rejeitada. Mesmo com recarga gratuita, o investimento máximo para cinco anos seria R$ 18.661,5072. Esse extremo não é uma tarifa proposta.

O piloto Copel tem horizonte de até 12 meses e inclui outras parcelas da fatura. Não é tarifa Coelba nem tabela nacional. A revisão editorial registra a aprovação da modalidade nacional em 11/12/2026 sem transformar o piloto em garantia de preços durante o investimento. O artigo permanece em revisão para reenvio à EnergyC, não publicado pela instituição.

Os testes atuais validam o modelo puro, 201 valores de diferença tarifária, metas, limites de consumo/potência, entradas inválidas e ausência de tarifas negativas. A interface é verificada nas cinco páginas, dois temas e cinco larguras, incluindo cópia, CSV, URLs válidas/antigas/inválidas e fallback sem JavaScript. A revisão de dezembro passou em 319 verificações no Edge com Playwright. Abaixo permanece o histórico das verificações anteriores, não a descrição do modelo atual.

## Verificação executada

A versão foi exercitada no Microsoft Edge em modo headless com Playwright Python. A suíte é nova e substitui os testes da antiga galeria. As capturas e o JSON detalhado ficam fora do pacote público.

- Regressão dos quatro cenários, eficiência, capacidade e consumo, investimento único, degradação, manutenção, desconto e recuperação.
- Entradas inválidas, eficiência zero, NaN, infinito, números negativos e inteiros obrigatórios.
- Margem zero/negativa, dias zero, energia zero, vida insuficiente, degradação de 100% e limites numéricos.
- Cinco páginas, temas claro e escuro, larguras 320, 390, 768, 1280 e 1440: 50 combinações.
- Abertura de rotas, imagens, ausência de overflow da página e verificação interna dos painéis e controles da calculadora.
- Presets e sincronização de campos/sliders, relação de preços, reset, cópia, CSV, reconstituição de URL e URL inválida.
- Etapas e reset Odoo, cálculo proporcional e snapshot da dieta, troca de figura e zoom do TCC.
- Foco do menu móvel, Escape, retorno de foco do diálogo, persistência de tema, recarga e prefixo de subpasta.
- Conteúdo e navegação sem JavaScript, erros de execução e requisições de rede.

Na execução registrada, 296 verificações automatizadas passaram. A inspeção visual de capturas levou à correção do corte interno da calculadora em telas pequenas. Os testes agora verificam esse problema diretamente, pois apenas medir a largura do documento não o detectava.

A revisão dos dois casos Amara acrescentou verificações de largura interna dos diagramas, alternância entre oferta e itens, referência comum da oferta, consistência entre totais e linhas, estado acessível dos botões, uso por teclado, reset com retorno do foco e conteúdo sem JavaScript. A execução dessa revisão aprovou 314 verificações, incluindo novamente as 50 combinações de página, tema e largura.

Uma conferência adicional calculou o contraste de 36 pares da paleta: texto principal, secundário e acento sobre seis superfícies em ambos os temas. Todos ficaram acima de 4,5:1, com menor valor de 5,19:1. Esse cálculo de tokens não substitui uma auditoria de todos os estados renderizados.

A auditoria final conferiu 101 referências locais entre links, ativos e âncoras, sem destinos ausentes nem IDs duplicados nas cinco páginas. O artigo público foi comparado ao trecho autoral da fonte e permaneceu idêntico, incluindo referências. O iniciador de prévia respondeu HTTP 200 nas cinco rotas, e o processo usado nesse teste foi encerrado.

O antivírus local injetou requisições próprias no navegador durante a validação. Elas foram identificadas como tráfego do ambiente e registradas separadamente. Nenhuma configuração de segurança foi alterada. O código do aplicativo não faz requisições a serviços externos durante o uso das demonstrações.

## Revisões e limites

Foram realizadas passagens editorial, visual e técnica, incluindo revisão independente de fontes, código, links e capturas. As páginas não publicam os extratos usados na preparação.

A validação de teclado e cores é básica, não uma certificação completa de acessibilidade. Não foram executados testes com leitor de tela, Safari, Firefox ou dispositivos físicos. Os links externos foram usados como referências, sem prometer disponibilidade futura. A publicação inicial foi autorizada e conferida no GitHub Pages. Cada atualização exige conferir novamente o deploy e o conteúdo servido.
