---
target: "https://agentes.metodosdigitais.org/"
total_score: 28
max_score: 40
na_heuristics: 
p0_count: 0
p1_count: 3
target_identity: "url:https://agentes.metodosdigitais.org/"
timestamp: 2026-12-03T11-34-16Z
slug: agentes-metodosdigitais-org
---
# Critique — Agentes Acadêmicos (https://agentes.metodosdigitais.org/)
Method: dual-agent (A: design review subagent · B: detector + browser evidence subagent)

## Design Health Score
| # | Heurística | Nota | Questão-chave |
|---|-----------|------|-----------|
| 1 | Visibilidade do estado | 3/4 | Navegação ativa e contagens orientam; falta progresso em páginas longas |
| 2 | Mundo real | 3/4 | "Entenda" e glossário reduzem jargão; "harness" chega cedo |
| 3 | Controle e liberdade | 3/4 | Sempre há saída; falta sumário para voltar a um passo em páginas longas |
| 4 | Consistência | 3/4 | "Como usar" × "Como utilizar"; rótulo de tema em PT na versão EN |
| 5 | Prevenção de erro | 3/4 | Selects fechados e filtro limpo; nada destrutivo exposto |
| 6 | Reconhecimento | 3/4 | Tudo visível — às vezes demais: 8 pílulas, 16 letras |
| 7 | Flexibilidade | 2/4 | Sem sumário ancorado, sem atalhos de leitura em documentos longos |
| 8 | Minimalismo | 2/4 | A home acumula apresentação, curso, catálogo, filtros, trilhas e roadmap |
| 9 | Recuperação de erro | 2/4 | Fallback de cópia existe; nenhum fluxo de erro desenhado |
| 10 | Ajuda e documentação | 4/4 | Camada didática real, não FAQ decorativa |
| **Total** | | **28/40** | Good (70%) |

## Especificidade de design
Autoral na voz, intercambiável na composição: hero de duas colunas, cards de estatística, grade de cards, filtros, ficha lateral. A especificidade mora no conteúdo, não na interação.

Detector: 367 achados (361 warnings, 6 advisories), exit 2.
- low-contrast 142 (inflado por análise estática que cruza tokens de tema claro e escuro; medido no navegador: 11 falhas reais no claro, 69 no escuro)
- side-tab 93 (borda colorida de 3 px à esquerda nos cartões)
- undersized-ui-text 48, skipped-heading 34, tiny-text 31, border-accent-on-rounded 9, cramped-padding 2, kicker 2, em-dash 6

## Impressão geral
Site sério, honesto e bem escrito; o problema não é credibilidade, é decisão editorial. A maior oportunidade: fazer uma única coisa na primeira dobra em vez de seis.

## O que funciona
1. Painel "Por onde começar" da home.
2. /entenda-anatomia.html — grade de oito componentes que ensina por estrutura.
3. Ficha de skill: "o que resolve → requisitos → instalação → evidências → limites → citação".

## Problemas prioritários
### P1 — Tema escuro derruba o skip link e 69 elementos de texto
"Pular para o conteúdo" fica branco sobre #86efac (1,4:1) quando recebe foco. Micro-rótulos de 11,8 px ficam entre 3,68:1 e 4,27:1.
Fix: token de cor do skip link por tema e contraste mínimo 4,5:1 nos micro-rótulos. Comando: /impeccable colorize

### P1 — "Por onde começar" desaparece abaixo de 1000 px
`.hero-panel{display:none}` em max-width:1000px. O melhor elemento de onboarding some no celular e no tablet.
Fix: cartão compacto após o hero em telas estreitas. Comando: /impeccable adapt

### P1 — Cabeçalho mobile consome a primeira dobra
149 px na home PT e 201 px em /en/ a 390 px; links de navegação com 40 px de altura.
Fix: menu recolhível, 44 px de alvo, idioma e tema dentro dele. Comando: /impeccable adapt

### P2 — A home não escolhe sua tarefa principal
Três CTAs no hero, "Contribuir" repetido no cabeçalho, sete controles antes do primeiro resultado.
Fix: prioridade declarada ("Encontre sua primeira skill"), filtros atrás de "Refinar resultados". Comando: /impeccable layout

### P2 — Hierarquia de títulos quebrada nas 16 páginas de skill
h2 "Links do pacote" → h4 "Ficha" (34 ocorrências no detector, 16 PT + 16 EN + 2).
Fix: h3. Comando: /impeccable polish

## Personas
Jordan: filtros de especialista (Tipo, Status, Maturidade, Etapa, Disciplina) antes de qualquer recompensa; "harness" no primeiro card de anatomia.
Casey: 149/201 px de cabeçalho a 390 px; alvos de 40 px; CTA "Contribuir com uma skill" sozinho na segunda linha.
Sam: skip link 1,4:1 no escuro; h2→h4 nas skills; aria-label de tema em português na versão inglesa.

## Observações menores
- "Como usar" (menu) e "Como utilizar" (CTA) parecem coisas diferentes.
- Logotipo circular com detalhe demais no tamanho renderizado.
- Estatísticas "8 disponíveis × 8 no roadmap" com peso idêntico.
- Seis links de pacote repetidos na lateral e no fim da ficha.
- em-dash em três páginas da seção Entenda: aceitável em PT editorial, mas convém uniformizar.

## Perguntas
1. Se o produto existe para iniciantes, por que a primeira experiência pede que escolham entre taxonomias, trilhas e filtros antes de receber uma skill?
2. O que mudaria se "evidência, limites e versão citável" fosse a assinatura visual central?
3. O site é curso, biblioteca ou infraestrutura de publicação? Enquanto for os três na mesma dobra, qual o usuário entende que está usando?

## Evidência
- Detector: `/home/hermes/assessment-b-detector.json`, 367 achados.
- Navegador: zero erros de console; sem overflow em 390 e 1440 px; 100,2 KB e 7 requisições na home.
- Contraste medido: claro 17,74:1 principal / 4,83:1 secundário; escuro 16,54:1 / 7,70:1.
- Sem sobreposição visual: o overlay exige PRODUCT.md e DESIGN.md, que o projeto não tem.
- Falso positivo confirmado: o botão "Copiar BibTeX" tem texto visível (não é controle sem nome).
