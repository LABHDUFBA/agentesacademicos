"""Copy longa da seção "Entenda" do hub ScholarSkills.

Separado de content.py porque é uma seção inteira, com oito páginas em dois
idiomas: mudar um parágrafo não deve obrigar a editar o renderizador, e o
renderizador não deve carregar prosa. Placeholders entre chaves são resolvidos
por _fill() em build_site.py ({rel}, {catalogue}, {glossario}, {entenda_agentes}…).

Regra editorial desta seção: nenhuma afirmação sobre produto ou modelo sem
verificação datada. Onde o dado ainda não foi conferido, o texto diz que está
em verificação em vez de preencher com estimativa.
"""

# Rótulos do percurso, na ordem em que aparecem na navegação da seção.
TRILHA = {
    "pt": [
        ("entenda", "Visão geral"),
        ("entenda_agentes", "O que é um agente"),
        ("entenda_funciona", "Como funciona"),
        ("entenda_anatomia", "Anatomia"),
        ("entenda_tipos", "Tipos"),
        ("entenda_escolha", "Escolha um agente"),
        ("entenda_limites", "Limites e risco"),
        ("glossario", "Glossário"),
    ],
    "en": [
        ("entenda", "Overview"),
        ("entenda_agentes", "What an agent is"),
        ("entenda_funciona", "How it works"),
        ("entenda_anatomia", "Anatomy"),
        ("entenda_tipos", "Types"),
        ("entenda_escolha", "Choosing an agent"),
        ("entenda_limites", "Limits and risk"),
        ("glossario", "Glossary"),
    ],
}

H = {
    "entenda": {
        "pt": ("Entenda os agentes", "Uma porta de entrada para quem nunca usou um agente de IA — e quer saber o que ele faz, com o que se parece por dentro e onde termina a responsabilidade humana."),
        "en": ("Understand agents", "An entry point for readers who have never used an AI agent — what it does, what it looks like inside, and where human responsibility begins and ends."),
    },
    "entenda_agentes": {
        "pt": ("O que é um agente de IA", "A definição mínima, a distinção em relação a um chatbot e o que a palavra autonomia não significa."),
        "en": ("What an AI agent is", "The minimal definition, the difference from a chatbot, and what the word autonomy does not mean."),
    },
    "entenda_funciona": {
        "pt": ("Como um agente realiza uma tarefa", "O ciclo de objetivo, plano, ação, observação e verificação — com os pontos em que o trabalho pode e deve parar."),
        "en": ("How an agent carries out a task", "The loop of goal, plan, action, observation and verification — and the points where work can and should stop."),
    },
    "entenda_anatomia": {
        "pt": ("Anatomia de um agente", "Oito componentes que este site usa para descrever a anatomia de um agente, do modelo à pessoa responsável."),
        "en": ("Anatomy of an agent", "Eight components present in any serious agent, from the model to the accountable person."),
    },
    "entenda_tipos": {
        "pt": ("Tipos de agentes", "Quatro eixos independentes — interação, autonomia, ambiente e modelo econômico — em vez de uma lista única de categorias."),
        "en": ("Types of agents", "Four independent axes — interaction, autonomy, environment and economic model — instead of a single list of categories."),
    },
    "entenda_escolha": {
        "pt": ("Escolha um agente", "O que perguntar antes de adotar um agente, e por que agente, modelo, provedor e cobrança são quatro decisões distintas."),
        "en": ("Choosing an agent", "What to ask before adopting an agent, and why agent, model, provider and billing are four separate decisions."),
    },
    "entenda_limites": {
        "pt": ("Limites, riscos e responsabilidade", "O que um agente não faz, o que ele faz sem avisar e quem responde pelo resultado."),
        "en": ("Limits, risks and responsibility", "What an agent does not do, what it does without telling you, and who answers for the result."),
    },
    "glossario": {
        "pt": ("Glossário", "Termos usados nesta seção e no catálogo, cada um com definição de uma frase, exemplo e o que ele não é."),
        "en": ("Glossary", "Terms used in this section and in the catalogue, each with a one-sentence definition, an example and what it is not."),
    },
}

BODY = {}

# ---------------------------------------------------------------------------
# 1. Visão geral
# ---------------------------------------------------------------------------
BODY["entenda"] = {
"pt": """
<p class="lede-strong">Você pede a uma IA que faça uma revisão de literatura. O modelo interpreta o pedido.
O agente organiza as etapas, decide o que consultar primeiro e quando parar. As ferramentas abrem bases,
baixam PDFs e gravam arquivos. A skill fornece o procedimento de pesquisa. Você define o objetivo,
acompanha as decisões e responde pelo que for publicado.</p>

<p>Essa cena tem cinco personagens, e o site inteiro depende de você conseguir distingui-los. É por isso
que esta seção existe: o <a href="{catalogue}">catálogo</a> descreve procedimentos para agentes, mas
quem nunca viu um agente funcionar não tem onde encaixar a informação.</p>

<figure class="diagram-figure">
<svg class="dg" viewBox="0 0 720 560" role="img" aria-labelledby="map-t map-d">
  <title id="map-t">Mapa mental: pessoa, agente, modelo, skill, memória, ferramentas e resultado</title>
  <desc id="map-d">A pessoa define objetivo e limites e fica no topo. Abaixo, o agente coordena o trabalho e
  consulta três componentes: o modelo, que interpreta e propõe ações; a skill, que orienta o procedimento; e a
  memória, que registra o que já aconteceu. O agente aciona ferramentas — APIs, programas, bases, web — e obtém
  um resultado, que volta para a verificação humana.</desc>
  <defs><marker id="map-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>
  <g class="dg-line"><path d="M360 96 V132" marker-end="url(#map-a)"/>
    <path d="M360 208 V244 H150 V270" marker-end="url(#map-a)"/>
    <path d="M360 208 V270" marker-end="url(#map-a)"/>
    <path d="M360 208 V244 H570 V270" marker-end="url(#map-a)"/>
    <path d="M130 352 V372"/><path d="M360 352 V372"/><path d="M590 352 V372"/>
    <path d="M130 372 H590"/><path d="M360 372 V392" marker-end="url(#map-a)"/>
    <path d="M360 466 V500" marker-end="url(#map-a)"/></g>
  <g class="dg-box"><rect x="230" y="34" width="260" height="62" rx="10"/>
    <text x="360" y="60" text-anchor="middle" class="dg-h">Pessoa</text>
    <text x="360" y="80" text-anchor="middle" class="dg-t">define objetivo e limites</text></g>
  <g class="dg-box dg-agent"><rect x="250" y="132" width="220" height="76" rx="10"/>
    <text x="360" y="162" text-anchor="middle" class="dg-h">Agente</text>
    <text x="360" y="182" text-anchor="middle" class="dg-t">coordena o trabalho</text>
    <text x="360" y="198" text-anchor="middle" class="dg-t dg-small">decide o próximo passo</text></g>
  <g class="dg-box"><rect x="30" y="270" width="200" height="82" rx="10"/>
    <text x="130" y="298" text-anchor="middle" class="dg-h">Modelo</text>
    <text x="130" y="318" text-anchor="middle" class="dg-t">interpreta e propõe</text></g>
  <g class="dg-box dg-skill"><rect x="260" y="270" width="200" height="82" rx="10"/>
    <text x="360" y="298" text-anchor="middle" class="dg-h">Skill</text>
    <text x="360" y="318" text-anchor="middle" class="dg-t">orienta o procedimento</text></g>
  <g class="dg-box"><rect x="490" y="270" width="200" height="82" rx="10"/>
    <text x="590" y="298" text-anchor="middle" class="dg-h">Memória</text>
    <text x="590" y="318" text-anchor="middle" class="dg-t">registra o já feito</text></g>
  <g class="dg-box"><rect x="230" y="392" width="260" height="74" rx="10"/>
    <text x="360" y="418" text-anchor="middle" class="dg-h">Ferramentas</text>
    <text x="360" y="438" text-anchor="middle" class="dg-t">APIs · programas · bases · web</text></g>
  <g class="dg-box dg-out"><rect x="215" y="500" width="290" height="52" rx="10"/>
    <text x="360" y="524" text-anchor="middle" class="dg-h">Resultado</text>
    <text x="360" y="542" text-anchor="middle" class="dg-t">verificação humana</text></g>
</svg>
<figcaption>O agente não é o modelo, e a skill não é o agente. O agente aciona as ferramentas; modelo, skill e
memória condicionam o que ele pode fazer. Cada seta é uma dependência que pode falhar.</figcaption>
</figure>

<h2 class="sec-h">O percurso</h2>
<p>Oito páginas, na ordem em que fazem sentido. Você pode ler em sequência ou pular direto para o que
precisa resolver agora.</p>

<ol class="path-steps">
  <li><a href="{rel}{entenda_agentes}"><strong>O que é um agente de IA</strong></a> — definição mínima, e a
  diferença em relação a um chatbot.</li>
  <li><a href="{rel}{entenda_funciona}"><strong>Como um agente realiza uma tarefa</strong></a> — o ciclo, os
  pontos de parada e o que significa verificar.</li>
  <li><a href="{rel}{entenda_anatomia}"><strong>Anatomia de um agente</strong></a> — modelo, instruções,
  harness, skill, ferramentas, memória, verificação, pessoa responsável.</li>
  <li><a href="{rel}{entenda_tipos}"><strong>Tipos de agentes</strong></a> — quatro eixos que evitam a
  confusão entre aberto, gratuito e local.</li>
  <li><a href="{rel}{entenda_escolha}"><strong>Escolha um agente</strong></a> — as perguntas que decidem a
  adoção, e as quatro decisões que costumam ser confundidas numa só.</li>
  <li><a href="{rel}{entenda_limites}"><strong>Limites e responsabilidade</strong></a> — o que o agente faz
  sem avisar, e quem responde.</li>
  <li><a href="{rel}{glossario}"><strong>Glossário</strong></a> — os termos-chave do percurso, com definição, exemplo e
  “não confundir com”.</li>
</ol>

<div class="callout">
  <p><strong>A frase que resume a seção.</strong> A skill não é o agente: é um protocolo legível pelo agente
  para realizar uma tarefa de maneira delimitada, verificável e reutilizável
  [[cite:agentskills-spec|especificação]].</p>
</div>

<p>Se você já sabe tudo isso e veio atrás do procedimento, o caminho é direto: escolha uma
<a href="{catalogue}">skill no catálogo</a>, siga <a href="{using}">como instalar e usar</a> e confira as
<a href="{evidence}">evidências</a> de que ela foi testada.</p>
""",
"en": """
<p class="lede-strong">You ask an AI to conduct a literature review. The model interprets the request.
The agent organises the steps, decides what to consult first and when to stop. Tools open databases,
download PDFs and write files. The skill supplies the research procedure. You set the goal, follow the
decisions and answer for anything published.</p>

<p>That scene has five characters, and the whole site depends on your being able to tell them apart.
This section exists for that reason: the <a href="{catalogue}">catalogue</a> describes procedures for
agents, but a reader who has never seen an agent at work has nowhere to put the information.</p>

<figure class="diagram-figure">
<svg class="dg" viewBox="0 0 720 560" role="img" aria-labelledby="map-te map-de">
  <title id="map-te">Mental map: person, agent, model, skill, memory, tools and result</title>
  <desc id="map-de">The person sets the goal and the limits and stays at the top. Below, the agent coordinates
  the work and consults three components: the model, which interprets and proposes actions; the skill, which governs the
  procedure; and memory, which records what has already happened. The agent calls tools — APIs, programs,
  databases, the web — and obtains a result, which returns to human verification.</desc>
  <defs><marker id="map-ae" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>
  <g class="dg-line"><path d="M360 96 V132" marker-end="url(#map-ae)"/>
    <path d="M360 208 V244 H150 V270" marker-end="url(#map-ae)"/>
    <path d="M360 208 V270" marker-end="url(#map-ae)"/>
    <path d="M360 208 V244 H570 V270" marker-end="url(#map-ae)"/>
    <path d="M130 352 V372"/><path d="M360 352 V372"/><path d="M590 352 V372"/>
    <path d="M130 372 H590"/><path d="M360 372 V392" marker-end="url(#map-ae)"/>
    <path d="M360 466 V500" marker-end="url(#map-ae)"/></g>
  <g class="dg-box"><rect x="230" y="34" width="260" height="62" rx="10"/>
    <text x="360" y="60" text-anchor="middle" class="dg-h">Person</text>
    <text x="360" y="80" text-anchor="middle" class="dg-t">sets goal and limits</text></g>
  <g class="dg-box dg-agent"><rect x="250" y="132" width="220" height="76" rx="10"/>
    <text x="360" y="162" text-anchor="middle" class="dg-h">Agent</text>
    <text x="360" y="182" text-anchor="middle" class="dg-t">coordinates the work</text>
    <text x="360" y="198" text-anchor="middle" class="dg-t dg-small">decides the next step</text></g>
  <g class="dg-box"><rect x="30" y="270" width="200" height="82" rx="10"/>
    <text x="130" y="298" text-anchor="middle" class="dg-h">Model</text>
    <text x="130" y="318" text-anchor="middle" class="dg-t">interprets, proposes</text></g>
  <g class="dg-box dg-skill"><rect x="260" y="270" width="200" height="82" rx="10"/>
    <text x="360" y="298" text-anchor="middle" class="dg-h">Skill</text>
    <text x="360" y="318" text-anchor="middle" class="dg-t">governs the procedure</text></g>
  <g class="dg-box"><rect x="490" y="270" width="200" height="82" rx="10"/>
    <text x="590" y="298" text-anchor="middle" class="dg-h">Memory</text>
    <text x="590" y="318" text-anchor="middle" class="dg-t">records what was done</text></g>
  <g class="dg-box"><rect x="230" y="392" width="260" height="74" rx="10"/>
    <text x="360" y="418" text-anchor="middle" class="dg-h">Tools</text>
    <text x="360" y="438" text-anchor="middle" class="dg-t">APIs · programs · databases · web</text></g>
  <g class="dg-box dg-out"><rect x="215" y="500" width="290" height="52" rx="10"/>
    <text x="360" y="524" text-anchor="middle" class="dg-h">Result</text>
    <text x="360" y="542" text-anchor="middle" class="dg-t">human verification</text></g>
</svg>
<figcaption>The agent is not the model, and the skill is not the agent. The agent calls the tools; model, skill
and memory condition what it may do. Every arrow is a dependency that can fail.</figcaption>
</figure>

<h2 class="sec-h">The path</h2>
<p>Eight pages, in the order that makes sense. Read them in sequence or jump to what you need now.</p>

<ol class="path-steps">
  <li><a href="{rel}{entenda_agentes}"><strong>What an AI agent is</strong></a> — minimal definition, and the
  difference from a chatbot.</li>
  <li><a href="{rel}{entenda_funciona}"><strong>How an agent carries out a task</strong></a> — the loop, the
  stopping points, and what verification means.</li>
  <li><a href="{rel}{entenda_anatomia}"><strong>Anatomy of an agent</strong></a> — model, instructions,
  harness, skill, tools, memory, verification, accountable person.</li>
  <li><a href="{rel}{entenda_tipos}"><strong>Types of agents</strong></a> — four axes that keep open, free
  and local from collapsing into one word.</li>
  <li><a href="{rel}{entenda_escolha}"><strong>Choosing an agent</strong></a> — the questions that decide
  adoption, and the four decisions usually mistaken for one.</li>
  <li><a href="{rel}{entenda_limites}"><strong>Limits and responsibility</strong></a> — what the agent does
  without telling you, and who answers for it.</li>
  <li><a href="{rel}{glossario}"><strong>Glossary</strong></a> — the path's key terms, with definition, example and
  “not to be confused with”.</li>
</ol>

<div class="callout">
  <p><strong>The sentence that sums up this section.</strong> The skill is not the agent: it is a protocol
  legible to the agent for carrying out a task in a bounded, verifiable and reusable way [[cite:agentskills-spec|specification]].</p>
</div>

<p>If you already know all this and came for the procedure, go straight to a
<a href="{catalogue}">skill in the catalogue</a>, follow <a href="{using}">how to install and use it</a> and
check the <a href="{evidence}">evidence</a> that it was tested.</p>
""",
}

# ---------------------------------------------------------------------------
# 2. O que é um agente
# ---------------------------------------------------------------------------
BODY["entenda_agentes"] = {
"pt": """
<p class="lede-strong">Um agente de IA é um sistema que usa um modelo para interpretar objetivos, decidir
próximos passos, acionar ferramentas, manter informação sobre a tarefa e verificar resultados.</p>

<p>Cada verbo dessa frase corresponde a uma capacidade que pode faltar. Sem <em>interpretar objetivos</em>,
o sistema só executa comando. Sem <em>decidir próximos passos</em>, é um pipeline de passos fixos. Sem
<em>acionar ferramentas</em>, produz texto sobre o mundo em vez de agir nele. Sem <em>manter informação</em>,
esquece o que já fez e repete erros. Sem <em>verificar</em>, não sabe se funcionou. A definição não é
invenção deste site: é a convergência entre a taxonomia clássica de agentes autônomos, a definição de sistemas
multiagentes e os levantamentos recentes de agentes baseados em modelos de linguagem
[[cite:russell-norvig-2020,franklin-graesser-1997,wooldridge-2009,wang-2024-survey|definição]].</p>

<h2 class="sec-h">Chatbot e agente</h2>
<p>A distinção útil é de escopo, não de essência:</p>
<div class="compare">
  <div class="compare-col">
    <h3>Um chatbot responde a uma mensagem</h3>
    <p>O ciclo termina na resposta. A pessoa lê, decide e executa o resto.</p>
  </div>
  <div class="compare-col">
    <h3>Um agente organiza e executa uma sequência de ações</h3>
    <p>O ciclo continua depois da resposta: consulta outra fonte, abre o arquivo, roda o teste, corrige o
    passo e só então devolve.</p>
  </div>
</div>
<p>Transformar isso numa oposição absoluta seria falso nos dois sentidos. Muitos chatbots já incorporam
capacidades agênticas — chamam uma ferramenta, lembram o histórico, encadeiam etapas. E nem todo agente é
autônomo: muitos operam com aprovação humana nos passos sensíveis [[cite:oecd-2026-agentic,franklin-graesser-1997|definição]]. “Agente” descreve uma arquitetura
de controle, não um grau de independência.</p>

<h2 class="sec-h">O que autonomia não significa</h2>
<div class="callout">
  <p><strong>Autonomia não é ausência de controle humano.</strong> Significa que o sistema pode escolher e
  executar alguns passos dentro de limites definidos antes. Quem define os limites continua sendo uma
  pessoa — e é essa pessoa que responde pelo resultado.</p>
</div>
<p>Para um projeto acadêmico, a diferença é decisiva. O site não apresenta agentes como pesquisadores
independentes, e sim como infraestrutura de ação delegada e supervisionada. A delegação é explícita: o que
foi delegado, com que ferramentas, sob que condições e com que verificação.</p>

<h2 class="sec-h">Três perguntas que separam promessa de capacidade</h2>
<ol class="path-steps">
  <li><strong>O que ele pode fazer sem mim?</strong> Liste as ações permitidas. Se a lista não existe, o
  agente está operando por conta própria.</li>
  <li><strong>O que ele faz quando não sabe?</strong> Um agente que inventa em vez de parar é um gerador de
  erro com boa redação.</li>
  <li><strong>Como eu confiro o que ele fez?</strong> Sem registro e sem artefato, a resposta é uma
  afirmação sobre o trabalho, não o trabalho.</li>
</ol>

<p>Continue em <a href="{rel}{entenda_funciona}">Como um agente realiza uma tarefa</a>.</p>
""",
"en": """
<p class="lede-strong">An AI agent is a system that uses a model to interpret goals, decide the next steps,
call tools, keep information about the task and verify results.</p>

<p>Every verb in that sentence names a capability that can be missing. Without <em>interpreting goals</em>,
the system only runs commands. Without <em>deciding next steps</em>, it is a pipeline of fixed steps.
Without <em>calling tools</em>, it produces text about the world instead of acting in it. Without
<em>keeping information</em>, it forgets what it did and repeats mistakes. Without <em>verifying</em>, it
cannot know whether it worked. The definition is not this site's invention: it is where the classic taxonomy
of autonomous agents, the definition of multi-agent systems and recent surveys of language-model agents
converge [[cite:russell-norvig-2020,franklin-graesser-1997,wooldridge-2009,wang-2024-survey|definition]].</p>

<h2 class="sec-h">Chatbot and agent</h2>
<div class="compare">
  <div class="compare-col">
    <h3>A chatbot answers a message</h3>
    <p>The cycle ends with the answer. The person reads it, decides and does the rest.</p>
  </div>
  <div class="compare-col">
    <h3>An agent organises and executes a sequence of actions</h3>
    <p>The cycle continues after the answer: queries another source, opens the file, runs the test, corrects
    the step and only then returns.</p>
  </div>
</div>
<p>Turning that into an absolute opposition would be false in both directions. Many chatbots already embed
agentic capabilities — they call a tool, remember history, chain steps. And not every agent is autonomous:
many operate with human approval at sensitive steps [[cite:oecd-2026-agentic,franklin-graesser-1997|definition]]. “Agent” describes a control architecture, not a
degree of independence.</p>

<h2 class="sec-h">What autonomy does not mean</h2>
<div class="callout">
  <p><strong>Autonomy is not the absence of human control.</strong> It means the system may choose and
  execute some steps within limits defined beforehand. Whoever defines the limits is still a person — and
  that person answers for the result.</p>
</div>
<p>For an academic project the difference is decisive. This site does not present agents as independent
researchers but as infrastructure for delegated, supervised action. The delegation is explicit: what was
delegated, with which tools, under which conditions and with which verification.</p>

<h2 class="sec-h">Three questions that separate promise from capability</h2>
<ol class="path-steps">
  <li><strong>What can it do without me?</strong> List the permitted actions. If the list does not exist,
  the agent is acting on its own.</li>
  <li><strong>What does it do when it does not know?</strong> An agent that invents instead of stopping is
  an error generator with good prose.</li>
  <li><strong>How do I check what it did?</strong> Without a log and an artefact, the answer is a claim
  about the work, not the work.</li>
</ol>

<p>Continue to <a href="{rel}{entenda_funciona}">How an agent carries out a task</a>.</p>
""",
}

# ---------------------------------------------------------------------------
# 3. Como funciona
# ---------------------------------------------------------------------------
BODY["entenda_funciona"] = {
"pt": """
<p class="lede-strong">Um agente trabalha em ciclo: interpreta o objetivo, planeja, usa uma ferramenta,
observa o resultado, verifica e então continua, corrige ou para.</p>

<figure class="diagram-figure">
<svg class="dg" viewBox="0 0 640 520" role="img" aria-labelledby="cyc-t cyc-d">
  <title id="cyc-t">Ciclo de execução de um agente</title>
  <desc id="cyc-d">Seis etapas em sequência: objetivo, interpretar, planejar, usar ferramenta, observar
  resultado e verificar. Da verificação saem três caminhos: continuar, corrigir ou parar. O ciclo retorna ao
  planejamento enquanto o objetivo não estiver cumprido e o limite não tiver sido atingido.</desc>
  <defs><marker id="cyc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>
  <g class="dg-line">
    <path d="M150 70 V96" marker-end="url(#cyc-a)"/><path d="M210 120 H320" marker-end="url(#cyc-a)"/>
    <path d="M400 150 V176" marker-end="url(#cyc-a)"/><path d="M370 210 H240" marker-end="url(#cyc-a)"/>
    <path d="M180 240 V266" marker-end="url(#cyc-a)"/><path d="M215 305 H320" marker-end="url(#cyc-a)"/>
    <path d="M400 335 V361" marker-end="url(#cyc-a)"/>
    <path d="M430 395 H540 V120 H455" marker-end="url(#cyc-a)"/>
    <path d="M215 420 H96 V150 H150" marker-end="url(#cyc-a)"/>
  </g>
  <g class="dg-box"><rect x="60" y="24" width="180" height="46" rx="9"/><text x="150" y="52" text-anchor="middle" class="dg-h">Objetivo</text></g>
  <g class="dg-box"><rect x="210" y="96" width="190" height="54" rx="9"/><text x="305" y="118" text-anchor="middle" class="dg-h">Interpretar</text><text x="305" y="136" text-anchor="middle" class="dg-t">o que foi pedido</text></g>
  <g class="dg-box dg-agent"><rect x="320" y="176" width="180" height="54" rx="9"/><text x="410" y="198" text-anchor="middle" class="dg-h">Planejar</text><text x="410" y="216" text-anchor="middle" class="dg-t">próximo passo</text></g>
  <g class="dg-box"><rect x="150" y="210" width="190" height="54" rx="9"/><text x="245" y="232" text-anchor="middle" class="dg-h">Usar ferramenta</text><text x="245" y="250" text-anchor="middle" class="dg-t">agir fora do modelo</text></g>
  <g class="dg-box"><rect x="150" y="266" width="180" height="54" rx="9"/><text x="240" y="288" text-anchor="middle" class="dg-h">Observar</text><text x="240" y="306" text-anchor="middle" class="dg-t">o que voltou</text></g>
  <g class="dg-box dg-skill"><rect x="320" y="305" width="180" height="54" rx="9"/><text x="410" y="327" text-anchor="middle" class="dg-h">Verificar</text><text x="410" y="345" text-anchor="middle" class="dg-t">funcionou?</text></g>
  <g class="dg-box"><rect x="320" y="361" width="220" height="58" rx="9"/><text x="430" y="383" text-anchor="middle" class="dg-h">Continuar · corrigir · parar</text><text x="430" y="402" text-anchor="middle" class="dg-t">três saídas legítimas</text></g>
  <g class="dg-box"><rect x="40" y="420" width="210" height="58" rx="9"/><text x="145" y="442" text-anchor="middle" class="dg-h">Limites</text><text x="145" y="461" text-anchor="middle" class="dg-t">passos, tempo, custo, permissão</text></g>
</svg>
<figcaption>O ciclo não é infinito: ele termina por objetivo cumprido, por limite atingido ou por decisão humana.</figcaption>
</figure>

<h2 class="sec-h">Cada etapa deixa rastro — ou não deveria contar</h2>
<ol class="path-steps">
  <li><strong>Interpretar</strong> — transforma o pedido em critério de sucesso. Se o critério não pode ser
  escrito, a tarefa ainda não está pronta para ser delegada.</li>
  <li><strong>Planejar</strong> — escolhe a ordem das ações e as ferramentas necessárias. Um plano explícito
  é o que permite a uma pessoa discordar antes do dano.</li>
  <li><strong>Agir</strong> — chama a ferramenta. Aqui o sistema sai do texto e toca o mundo: escreve
  arquivo, consulta API, envia mensagem.</li>
  <li><strong>Observar</strong> — lê o que voltou, inclusive o erro. Boa parte das falhas de agente começa em
  observar mal: aceitar uma página de bloqueio como se fosse resultado.</li>
  <li><strong>Verificar</strong> — compara o observado com o critério. Sem esta etapa, o agente confunde
  “executei” com “deu certo”.</li>
  <li><strong>Decidir</strong> — continuar, corrigir ou parar. Parar é resultado legítimo, e um agente que
  nunca para é um agente que não sabe que falhou.</li>
</ol>
<p>A distinção prática é entre fluxo fixo e ciclo aberto: quando o caminho é conhecido de antemão, um
encadeamento programado resolve e custa menos; o agente começa onde esse caminho deixa de ser previsível
[[cite:anthropic-building-effective-agents|diretriz técnica]].</p>
<p>Esse ciclo tem nome na literatura: raciocínio e ação intercalados, com a observação realimentando a decisão
seguinte, em vez de um plano calculado de uma vez [[cite:yao-2022-react|fundamento]]. A formulação importa
porque explica o custo e o risco: cada volta é uma chamada ao modelo, e cada observação pode estar errada.</p>

<h2 class="sec-h">Onde o ciclo quebra</h2>
<div class="compare">
  <div class="compare-col">
    <h3>Falhas de observação</h3>
    <p>O agente lê a resposta de erro como conteúdo, ou recebe página vazia e conclui “não há resultados”.
    Correção: validar o formato e o tamanho do que voltou antes de interpretar.</p>
  </div>
  <div class="compare-col">
    <h3>Falhas de verificação</h3>
    <p>O agente declara sucesso porque a chamada não levantou exceção. Correção: exigir um artefato
    verificável — arquivo, contagem, hash, trecho citado.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>Falhas de limite</h3>
    <p>O ciclo continua consumindo tempo e dinheiro sem convergir. Correção: teto de passos, de custo e de
    tempo, definidos antes.</p>
  </div>
  <div class="compare-col">
    <h3>Falhas de permissão</h3>
    <p>O agente tem acesso a mais do que a tarefa exige; um passo errado apaga ou publica. Correção:
    permissão mínima, e confirmação humana para o irreversível.</p>
  </div>
</div>

<p>O que entra em cada etapa é o assunto da <a href="{rel}{entenda_anatomia}">anatomia</a>.</p>
""",
"en": """
<p class="lede-strong">An agent works in a loop: it interprets the goal, plans, uses a tool, observes the
result, verifies, and then continues, corrects or stops.</p>

<figure class="diagram-figure">
<svg class="dg" viewBox="0 0 640 520" role="img" aria-labelledby="cyc-te cyc-de">
  <title id="cyc-te">Execution loop of an agent</title>
  <desc id="cyc-de">Six steps in sequence: goal, interpret, plan, use tool, observe result and verify.
  Verification has three exits: continue, correct or stop. The loop returns to planning while the goal is
  unmet and the limit has not been reached.</desc>
  <defs><marker id="cyc-ae" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>
  <g class="dg-line">
    <path d="M150 70 V96" marker-end="url(#cyc-ae)"/><path d="M210 120 H320" marker-end="url(#cyc-ae)"/>
    <path d="M400 150 V176" marker-end="url(#cyc-ae)"/><path d="M370 210 H240" marker-end="url(#cyc-ae)"/>
    <path d="M180 240 V266" marker-end="url(#cyc-ae)"/><path d="M215 305 H320" marker-end="url(#cyc-ae)"/>
    <path d="M400 335 V361" marker-end="url(#cyc-ae)"/>
    <path d="M430 395 H540 V120 H455" marker-end="url(#cyc-ae)"/>
    <path d="M215 420 H96 V150 H150" marker-end="url(#cyc-ae)"/>
  </g>
  <g class="dg-box"><rect x="60" y="24" width="180" height="46" rx="9"/><text x="150" y="52" text-anchor="middle" class="dg-h">Goal</text></g>
  <g class="dg-box"><rect x="210" y="96" width="190" height="54" rx="9"/><text x="305" y="118" text-anchor="middle" class="dg-h">Interpret</text><text x="305" y="136" text-anchor="middle" class="dg-t">what was asked</text></g>
  <g class="dg-box dg-agent"><rect x="320" y="176" width="180" height="54" rx="9"/><text x="410" y="198" text-anchor="middle" class="dg-h">Plan</text><text x="410" y="216" text-anchor="middle" class="dg-t">next step</text></g>
  <g class="dg-box"><rect x="150" y="210" width="190" height="54" rx="9"/><text x="245" y="232" text-anchor="middle" class="dg-h">Use a tool</text><text x="245" y="250" text-anchor="middle" class="dg-t">act outside the model</text></g>
  <g class="dg-box"><rect x="150" y="266" width="180" height="54" rx="9"/><text x="240" y="288" text-anchor="middle" class="dg-h">Observe</text><text x="240" y="306" text-anchor="middle" class="dg-t">what came back</text></g>
  <g class="dg-box dg-skill"><rect x="320" y="305" width="180" height="54" rx="9"/><text x="410" y="327" text-anchor="middle" class="dg-h">Verify</text><text x="410" y="345" text-anchor="middle" class="dg-t">did it work?</text></g>
  <g class="dg-box"><rect x="320" y="361" width="220" height="58" rx="9"/><text x="430" y="383" text-anchor="middle" class="dg-h">Continue · correct · stop</text><text x="430" y="402" text-anchor="middle" class="dg-t">three legitimate exits</text></g>
  <g class="dg-box"><rect x="40" y="420" width="210" height="58" rx="9"/><text x="145" y="442" text-anchor="middle" class="dg-h">Limits</text><text x="145" y="461" text-anchor="middle" class="dg-t">steps, time, cost, permission</text></g>
</svg>
<figcaption>The loop is not infinite: it ends when the goal is met, when a limit is reached, or by human decision.</figcaption>
</figure>

<h2 class="sec-h">Every step leaves a trace — or should not count</h2>
<ol class="path-steps">
  <li><strong>Interpret</strong> — turns the request into a success criterion. If the criterion cannot be
  written, the task is not ready to be delegated.</li>
  <li><strong>Plan</strong> — chooses the order of actions and the tools needed. An explicit plan is what
  lets a person disagree before the damage.</li>
  <li><strong>Act</strong> — calls the tool. Here the system leaves text and touches the world: writes a
  file, queries an API, sends a message.</li>
  <li><strong>Observe</strong> — reads what came back, errors included. Many agent failures start with bad
  observation: accepting a block page as if it were a result.</li>
  <li><strong>Verify</strong> — compares what was observed with the criterion. Without this step the agent
  confuses “I ran it” with “it worked”.</li>
  <li><strong>Decide</strong> — continue, correct or stop. Stopping is a legitimate result, and an agent
  that never stops is an agent that cannot tell it failed.</li>
</ol>
<p>The practical distinction is between a fixed flow and an open loop: when the path is known in advance, a
programmed chain solves it and costs less; an agent starts where that path stops being predictable
[[cite:anthropic-building-effective-agents|technical guidance]].</p>
<p>That loop has a name in the literature: interleaved reasoning and acting, each observation feeding the next
decision instead of a plan computed once [[cite:yao-2022-react|foundation]]. The formulation matters because it
explains both cost and risk: every turn is a model call, and every observation can be wrong.</p>

<h2 class="sec-h">Where the loop breaks</h2>
<div class="compare">
  <div class="compare-col">
    <h3>Observation failures</h3>
    <p>The agent reads an error response as content, or gets an empty page and concludes “no results”. Fix:
    validate format and size before interpreting.</p>
  </div>
  <div class="compare-col">
    <h3>Verification failures</h3>
    <p>The agent declares success because the call raised no exception. Fix: require a verifiable artefact —
    file, count, hash, quoted passage.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>Limit failures</h3>
    <p>The loop keeps burning time and money without converging. Fix: caps on steps, cost and time, set in
    advance.</p>
  </div>
  <div class="compare-col">
    <h3>Permission failures</h3>
    <p>The agent has access to more than the task requires; one wrong step deletes or publishes. Fix:
    minimal permission, and human confirmation for the irreversible.</p>
  </div>
</div>

<p>What goes into each step is the subject of the <a href="{rel}{entenda_anatomia}">anatomy</a>.</p>
""",
}

# ---------------------------------------------------------------------------
# 4. Anatomia
# ---------------------------------------------------------------------------
BODY["entenda_anatomia"] = {
"pt": """
<p class="lede-strong">Oito componentes, reunidos aqui como esquema analítico deste site — não como
ontologia universal. Reconhecê-los é o que permite comparar ferramentas em vez de comparar rótulos. A divisão
mínima da literatura técnica é mais econômica — modelo, contexto e ferramentas
[[cite:bojieli-ai-agent-book|formulação]] — e os levantamentos acadêmicos acrescentam planejamento, memória e
perfil de ação [[cite:wang-2024-survey|levantamento]].</p>

<h2 class="sec-h">Os oito componentes</h2>
<div class="cgrid">
  <article class="ccard"><h3>Modelo</h3><p>Interpreta linguagem e produz respostas. Define o teto de
  raciocínio e o custo por uso; não decide sozinho o que o sistema pode fazer.</p></article>
  <article class="ccard"><h3>Instruções</h3><p>Definem papel, regras e limites: o que o agente deve fazer,
  em que ordem, e o que nunca deve fazer. É texto, e por isso é auditável.</p></article>
  <article class="ccard"><h3>Harness</h3><p>A infraestrutura que envolve o modelo e o transforma em parte de
  um sistema operacional: administra instruções, ferramentas, estado, permissões, ciclos e verificações.</p></article>
  <article class="ccard"><h3>Skill</h3><p>Procedimento reutilizável para uma tarefa delimitada: quando usar,
  como fazer, como parar, como validar. Substituível sem trocar o agente.</p></article>
  <article class="ccard"><h3>Ferramentas</h3><p>Executam operações fora do modelo — APIs, programas, bases,
  navegador. São o que transforma decisão em ação e por isso concentram o risco.</p></article>
  <article class="ccard"><h3>Memória ou estado</h3><p>Conserva o que já aconteceu: arquivos, histórico,
  decisões tomadas. Sem estado, o agente repete passos e perde o fio da tarefa.</p></article>
  <article class="ccard"><h3>Verificação</h3><p>Avalia se a ação funcionou: teste, contagem, comparação com
  o esperado, leitura humana. É a diferença entre executar e conseguir.</p></article>
  <article class="ccard"><h3>Pessoa responsável</h3><p>Estabelece objetivos, autoriza ações sensíveis,
  interpreta resultados e responde pelo uso. Nenhum dos sete acima substitui esta.</p></article>
</div>

<h2 class="sec-h">Harness, em português</h2>
<p>O termo ficou em inglês porque não há tradução estabilizada. A melhor aproximação é
<strong>infraestrutura de execução do agente</strong>: o que existe entre o modelo e o mundo. O modelo sozinho
só produz texto; o harness é o que lhe dá um ciclo, ferramentas, memória, permissões e pontos de parada.</p>
<p>É por isso que a mesma pergunta — “qual é o melhor agente?” — não tem resposta: dois agentes com o mesmo
modelo podem se comportar de forma completamente diferente por causa do harness. Um pode pedir confirmação
antes de apagar arquivo e o outro não.</p>

<h2 class="sec-h">Modelo, agente, skill e ferramenta</h2>
<div class="compare">
  <div class="compare-col"><h3>Modelo</h3><p>Capacidade: interpreta e gera. Ex.: um modelo de linguagem
  acessado por API.</p></div>
  <div class="compare-col"><h3>Agente</h3><p>Ciclo: decide, age, observa e verifica, com permissões
  definidas.</p></div>
</div>
<div class="compare">
  <div class="compare-col"><h3>Skill</h3><p>Método: o procedimento escrito que o agente carrega para uma
  tarefa delimitada.</p></div>
  <div class="compare-col"><h3>Ferramenta</h3><p>Meio: o que executa a ação — a API, o programa, o
  navegador.</p></div>
</div>

<div class="callout">
  <p><strong>A confusão mais comum no catálogo.</strong> “Instalar uma skill” não instala um modelo nem um
  agente: copia um procedimento para uma pasta que o agente lê. Quem não tem agente não tem onde instalar.</p>
</div>

<p>A definição de skill não é analogia deste site. O formato — uma pasta com instruções, scripts e referências,
carregada quando a tarefa corresponde — tem especificação publicada [[cite:agentskills-spec|especificação]], e
é o mesmo mecanismo descrito na documentação do agente que o adotou primeiro
[[cite:anthropic-agent-skills-overview,anthropic-claude-code-skills|documentação]]. A ligação entre agente e
ferramentas externas também é padronizada [[cite:mcp-spec|norma]], o que permite trocar de harness sem
reescrever a ferramenta.</p>

<p>As combinações entre esses quatro componentes variam muito na prática — é o que a próxima página
organiza em <a href="{rel}{entenda_tipos}">eixos</a>.</p>
""",
"en": """
<p class="lede-strong">Eight components, gathered here as this site's analytical scheme — not a universal
ontology. Recognising them is what lets you compare tools instead of comparing labels. The minimal split in
technical writing is leaner — model, context and tools [[cite:bojieli-ai-agent-book|formulation]] — while
academic surveys add planning, memory and an action profile [[cite:wang-2024-survey|survey]].</p>

<h2 class="sec-h">The eight components</h2>
<div class="cgrid">
  <article class="ccard"><h3>Model</h3><p>Interprets language and produces answers. Sets the ceiling of
  reasoning and the cost per use; it does not decide on its own what the system may do.</p></article>
  <article class="ccard"><h3>Instructions</h3><p>Define role, rules and limits: what the agent should do, in
  what order, and what it must never do. It is text, and therefore auditable.</p></article>
  <article class="ccard"><h3>Harness</h3><p>The infrastructure around the model that turns it into part of an
  operating system: it manages instructions, tools, state, permissions, execution loops and checks.</p></article>
  <article class="ccard"><h3>Skill</h3><p>A reusable procedure for a bounded task: when to use it, how to do
  it, how to stop, how to validate. Replaceable without swapping the agent.</p></article>
  <article class="ccard"><h3>Tools</h3><p>Perform operations outside the model — APIs, programs, databases,
  browsers. They turn decision into action, and that is why they concentrate the risk.</p></article>
  <article class="ccard"><h3>Memory or state</h3><p>Keeps what already happened: files, history, decisions
  taken. Without state the agent repeats steps and loses the thread.</p></article>
  <article class="ccard"><h3>Verification</h3><p>Assesses whether the action worked: test, count, comparison
  with expectation, human reading. It is the difference between executing and succeeding.</p></article>
  <article class="ccard"><h3>Accountable person</h3><p>Sets goals, authorises sensitive actions, interprets
  results and answers for the use. None of the seven above replaces this one.</p></article>
</div>

<h2 class="sec-h">Harness, defined</h2>
<p>The term stays in English because no translation has stabilised. The closest description is
<strong>the agent's execution infrastructure</strong>: what exists between the model and the world. A model
alone only produces text; the harness gives it a loop, tools, memory, permissions and stopping points.</p>
<p>That is why “which is the best agent?” has no answer: two agents with the same model can behave completely
differently because of their harness. One may ask for confirmation before deleting a file; the other may not.</p>

<h2 class="sec-h">Model, agent, skill and tool</h2>
<div class="compare">
  <div class="compare-col"><h3>Model</h3><p>Capacity: interprets and generates. E.g. a language model behind
  an API.</p></div>
  <div class="compare-col"><h3>Agent</h3><p>Loop: decides, acts, observes and verifies, with defined
  permissions.</p></div>
</div>
<div class="compare">
  <div class="compare-col"><h3>Skill</h3><p>Method: the written procedure the agent loads for a bounded
  task.</p></div>
  <div class="compare-col"><h3>Tool</h3><p>Means: what performs the action — the API, the program, the
  browser.</p></div>
</div>

<div class="callout">
  <p><strong>The most common confusion in the catalogue.</strong> “Installing a skill” installs neither a
  model nor an agent: it copies a procedure into a folder the agent reads. Without an agent there is nothing
  to install it into.</p>
</div>

<p>The definition of a skill is not this site's analogy. The format — a folder with instructions, scripts and
references, loaded when the task matches — has a published specification [[cite:agentskills-spec|specification]],
and it is the same mechanism described in the documentation of the agent that adopted it first
[[cite:anthropic-agent-skills-overview,anthropic-claude-code-skills|documentation]]. The link between agent and
external tools is also standardised [[cite:mcp-spec|standard]], which is what lets you swap harnesses without
rewriting the tool.</p>

<p>The combinations among these four vary widely in practice — the next page organises them into
<a href="{rel}{entenda_tipos}">axes</a>.</p>
""",
}

# ---------------------------------------------------------------------------
# 5. Tipos
# ---------------------------------------------------------------------------
BODY["entenda_tipos"] = {
"pt": """
<p class="lede-strong">“Tipos de agentes” quer dizer coisas diferentes conforme quem fala. Quatro eixos
independentes respondem melhor do que uma lista única de categorias.</p>

<h2 class="sec-h">1. Modo de interação</h2>
<div class="cgrid">
  <article class="ccard"><h3>Conversacionais</h3><p>Trabalham principalmente por diálogo. A pessoa conduz, o
  sistema responde e propõe.</p></article>
  <article class="ccard"><h3>Executores</h3><p>Realizam tarefas em arquivos, terminais ou navegadores. O
  resultado é artefato, não mensagem.</p></article>
  <article class="ccard"><h3>Orquestradores</h3><p>Coordenam ferramentas ou outros agentes. O trabalho é
  distribuir e conferir.</p></article>
  <article class="ccard"><h3>Especializados</h3><p>Configurados para um domínio ou método: curadoria
  bibliográfica, análise de dados, revisão de código.</p></article>
</div>

<h2 class="sec-h">2. Grau de autonomia</h2>
<ol class="path-steps">
  <li><strong>Assistivo</strong> — sugere; a pessoa executa.</li>
  <li><strong>Supervisionado</strong> — executa após aprovação, passo a passo.</li>
  <li><strong>Semiautônomo</strong> — executa etapas delimitadas e pede ajuda nos pontos críticos.</li>
  <li><strong>Autônomo</strong> — trabalha por mais tempo dentro de limites definidos previamente.</li>
</ol>
<p>O eixo é de controle, não de qualidade: um agente assistivo com boa verificação é mais confiável que um
autônomo sem registro. A gradação também não é uma escala única: níveis de automação se descrevem por função
(obter informação, escolher opções, executar a ação) e não por um número global
[[cite:parasuraman-2000|tipologia]].</p>

<h2 class="sec-h">3. Ambiente</h2>
<p>Terminal · aplicativo desktop · navegador · editor de código · nuvem · instalação local. O ambiente decide
onde os dados passam e quem administra a máquina — duas perguntas que costumam ser mais importantes que a
lista de recursos.</p>

<h2 class="sec-h">4. Modelo econômico e abertura</h2>
<p>Aqui mora a confusão mais caras das três: <strong>aberto, gratuito e local são três coisas diferentes</strong>.</p>
<div class="compare">
  <div class="compare-col">
    <h3>Código aberto</h3>
    <p>O código pode ser lido, modificado e redistribuído sob uma licença. Não diz nada sobre o custo de
    operação. “Aberto” tem definição publicada, e ela trata de licença, não de preço
    [[cite:osi-osd|norma]].</p>
  </div>
  <div class="compare-col">
    <h3>Gratuito</h3>
    <p>Não há cobrança pelo software ou pelo uso, muitas vezes com limite de requisições ou de recursos.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>Local</h3>
    <p>Roda na máquina da pessoa. Pode ser aberto e gratuito, e ainda assim custar hardware e energia. Rodar
    localmente não garante sigilo: um harness instalado no computador pode enviar prompts a modelos em nuvem.</p>
  </div>
  <div class="compare-col">
    <h3>Proprietário</h3>
    <p>O código não é distribuído. Pode ser gratuito, e pode ser o mais adequado quando há suporte
    institucional e auditoria contratual.</p>
  </div>
</div>

<div class="callout">
  <p><strong>Combinações reais.</strong> Aberto e dependente de API paga. Proprietário e gratuito. Gratuito e
  com dados enviados à nuvem. Nenhuma dessas é contraditória — e é por isso que uma etiqueta única engana.</p>
</div>

<p>Com os quatro eixos na mão, a próxima página trata da decisão prática:
<a href="{rel}{entenda_escolha}">escolher um agente</a>.</p>
""",
"en": """
<p class="lede-strong">“Types of agents” means different things depending on who is speaking. Four
independent axes answer better than a single list of categories.</p>

<h2 class="sec-h">1. Mode of interaction</h2>
<div class="cgrid">
  <article class="ccard"><h3>Conversational</h3><p>Work mainly through dialogue. The person leads, the system
  answers and proposes.</p></article>
  <article class="ccard"><h3>Executors</h3><p>Carry out tasks in files, terminals or browsers. The result is
  an artefact, not a message.</p></article>
  <article class="ccard"><h3>Orchestrators</h3><p>Coordinate tools or other agents. The work is to distribute
  and check.</p></article>
  <article class="ccard"><h3>Specialised</h3><p>Configured for a domain or method: bibliographic curation,
  data analysis, code review.</p></article>
</div>

<h2 class="sec-h">2. Degree of autonomy</h2>
<ol class="path-steps">
  <li><strong>Assistive</strong> — suggests; the person executes.</li>
  <li><strong>Supervised</strong> — executes after approval, step by step.</li>
  <li><strong>Semi-autonomous</strong> — executes bounded stages and asks for help at critical points.</li>
  <li><strong>Autonomous</strong> — works for longer within limits defined in advance.</li>
</ol>
<p>This axis is about control, not quality: an assistive agent with good verification is more reliable than an
autonomous one with no record. It is also not a single ladder — levels of automation are described by function
(getting information, choosing options, executing the action), not by one global number
[[cite:parasuraman-2000|typology]].</p>

<h2 class="sec-h">3. Environment</h2>
<p>Terminal · desktop app · browser · code editor · cloud · local install. The environment decides where data
passes and who administers the machine — two questions that usually matter more than the feature list.</p>

<h2 class="sec-h">4. Economic model and openness</h2>
<p>Here lives the most expensive confusion of the three: <strong>open, free and local are three different
things</strong>.</p>
<div class="compare">
  <div class="compare-col">
    <h3>Open source</h3>
    <p>The code can be read, modified and redistributed under a licence. It says nothing about operating
    cost. “Open” has a published definition, and it is about licence, not price [[cite:osi-osd|standard]].</p>
  </div>
  <div class="compare-col">
    <h3>Free of charge</h3>
    <p>No payment for the software or the use, often with a limit on requests or resources.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>Local</h3>
    <p>Runs on the person's machine. It can be open and free and still cost hardware and electricity. Running
    locally does not guarantee privacy: a locally installed harness can send prompts to cloud models.</p>
  </div>
  <div class="compare-col">
    <h3>Proprietary</h3>
    <p>The code is not distributed. It can be free, and it can be the right choice where institutional
    support and contractual audit exist.</p>
  </div>
</div>

<div class="callout">
  <p><strong>Real combinations.</strong> Open and dependent on a paid API. Proprietary and free. Free with
  data sent to the cloud. None of these is contradictory — which is why a single label misleads.</p>
</div>

<p>With the four axes in hand, the next page deals with the practical decision:
<a href="{rel}{entenda_escolha}">choosing an agent</a>.</p>
""",
}

# ---------------------------------------------------------------------------
# 6. Escolha um agente
# ---------------------------------------------------------------------------
BODY["entenda_escolha"] = {
"pt": """
<p class="lede-strong">Antes de comparar produtos, separe quatro decisões que costumam ser tomadas como uma
só: o agente, o modelo, o provedor do modelo e a forma de cobrança.</p>

<h2 class="sec-h">As quatro decisões</h2>
<div class="cgrid">
  <article class="ccard"><h3>Agente (harness)</h3><p>Onde o trabalho acontece: interface, ferramentas,
  permissões, memória, pontos de parada.</p></article>
  <article class="ccard"><h3>Modelo</h3><p>Quem interpreta e propõe ações. Pode ser trocado dentro do mesmo
  agente, às vezes por tarefa.</p></article>
  <article class="ccard"><h3>Provedor</h3><p>Quem serve o modelo e sob que política de dados, retenção e
  disponibilidade.</p></article>
  <article class="ccard"><h3>Cobrança</h3><p>Assinatura, pagamento por uso ou custo de infraestrutura
  própria. Não se deduz da licença.</p></article>
</div>

<h2 class="sec-h">O que perguntar</h2>
<p>Estas são as perguntas que decidem adoção, na ordem em que costumam eliminar candidatos:</p>
<ol class="path-steps">
  <li><strong>Onde meus dados passam?</strong> Local, nuvem do fornecedor, provedor de modelo, terceiros.</li>
  <li><strong>Que permissões ele pede?</strong> Acesso a arquivos, terminal, navegador, credenciais — a
  superfície de ataque que os quadros de risco e as listas de segurança de agentes tratam primeiro
  [[cite:nist-2023-ai-rmf,owasp-agent-security|risco]].</li>
  <li><strong>Ele para?</strong> Existe confirmação antes de ação irreversível e teto de custo?</li>
  <li><strong>O que fica registrado?</strong> Log por passo, artefatos, possibilidade de reconstruir o que
  foi feito.</li>
  <li><strong>Suporta skills e ferramentas padronizadas?</strong> Ou cada extensão é proprietária?</li>
  <li><strong>Quanto custa por tarefa real?</strong> Somando software, modelo e infraestrutura.</li>
  <li><strong>Quem responde quando erra?</strong> Suporte, contrato, comunidade — e a pessoa que assina o
  resultado.</li>
  <li><strong>Quando foi verificado?</strong> Toda ficha precisa de data. Sem data, é propaganda.</li>
</ol>

<h2 class="sec-h">Agentes que existem hoje</h2>
<p>Critério sem exemplo não decide nada. Os cinco abaixo cobrem os tipos que um pesquisador encontra
primeiro, e cada um traz o dado que muda a escolha: onde roda e como recebe instruções. Conferido nas
páginas oficiais de cada projeto em <strong>4 de dezembro de 2026</strong>.</p>

<ul class="agent-list">
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/hermes.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://hermes-agent.nousresearch.com/" rel="noopener">Hermes Agent</a></strong><span class="agent-meta">MIT · terminal e chats</span></p>
    <p>Da Nous Research. Roda no terminal e vive em Telegram, Discord e Slack. Tem sistema próprio de
    skills — pastas com <code>SKILL.md</code> — e também lê <code>AGENTS.md</code>.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/openclaw.svg" alt="" width="24" height="24" decoding="async"><strong><a href="https://openclaw.ai/" rel="noopener">OpenClaw</a></strong><span class="agent-meta">MIT · chats e máquina própria</span></p>
    <p>Assistente aberto que roda no seu computador e aparece nas suas conversas. Estende-se por tools,
    skills e plugins.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/claude-code.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://claude.com/product/claude-code" rel="noopener">Claude Code</a></strong><span class="agent-meta">Comercial · terminal e IDE</span></p>
    <p>Da Anthropic. Usa o mesmo formato de skills em pasta com <code>SKILL.md</code> que este site adota —
    é contra ele que a compatibilidade costuma ser medida.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/codex.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://developers.openai.com/codex/" rel="noopener">Codex CLI</a></strong><span class="agent-meta">Apache-2.0 · terminal</span></p>
    <p>Da OpenAI. As instruções do projeto entram por <code>AGENTS.md</code>: a skill vira texto dessas
    instruções e os scripts ficam de fora [[cite:openai-codex-agents-md|documentação]].</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/gemini-cli.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://geminicli.com/" rel="noopener">Gemini CLI</a></strong><span class="agent-meta">Apache-2.0 · terminal</span></p>
    <p>Do Google. Contexto persistente por <code>GEMINI.md</code>, além de comandos próprios
    reutilizáveis [[cite:google-gemini-cli-gemini-md|documentação]].</p>
  </li>
</ul>

<p class="agent-nota">Clique no nome para abrir o site oficial do projeto. Os ícones são os arquivos oficiais de cada um, reproduzidos apenas para identificação.</p>

<p>Cline, Aider, Continue, Goose e OpenHands são outros harnesses abertos; não entraram nesta lista porque
ainda não conferimos a documentação de cada um para esta data.</p>

<p>Há razão para desconfiar de comparações prontas: os números que circulam medem conjuntos de tarefas
diferentes, com critérios de acerto diferentes, e raramente declaram o custo por tarefa concluída
[[cite:kapoor-2024-agents-matter|crítica]]. Um inventário de agentes implantados, com campos declarados de
autonomia, arquitetura e segurança, serve melhor como ponto de partida
[[cite:staufer-2025-agent-index|inventário]].</p>

<div class="callout">
  <p><strong>O que continua fora desta página.</strong> Desempenho, preço por tarefa e qualidade comparada.
  Para isso seria preciso medir na sua tarefa, com seus dados — e um número agregado alheio não substitui a
  sua verificação. O que esta página entrega é o mapa: quem é agente, quem é modelo, e o que perguntar antes
  de instalar qualquer um deles.</p>
</div>

<h2 class="sec-h">Sinais de alerta</h2>
<div class="compare">
  <div class="compare-col">
    <h3>“Totalmente autônomo”</h3>
    <p>Sem dizer com que permissões, com que limite e com que registro. Autonomia sem limite declarado é
    sinônimo de risco não mapeado.</p>
  </div>
  <div class="compare-col">
    <h3>“Open source” como argumento de custo</h3>
    <p>Software aberto pode exigir GPU, API paga e horas de configuração. O custo real inclui operação.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>Benchmark único</h3>
    <p>Um número agregado esconde a distribuição. Para pesquisa, importa o desempenho na sua tarefa, com
    seus dados e sua verificação.</p>
  </div>
  <div class="compare-col">
    <h3>Ausência de data</h3>
    <p>Ferramentas podem mudar de versão rapidamente. Ficha sem data de verificação não é informação, é memória do
    autor.</p>
  </div>
</div>

<p>Depois de escolher, o caminho é <a href="{using}">instalar e usar</a> — ou voltar aos
<a href="{rel}{entenda_limites}">limites</a>, se a decisão envolver dados de terceiros.</p>
""",
"en": """
<p class="lede-strong">Before comparing products, separate four decisions usually taken as one: the agent,
the model, the model provider and the billing model.</p>

<h2 class="sec-h">The four decisions</h2>
<div class="cgrid">
  <article class="ccard"><h3>Agent (harness)</h3><p>Where the work happens: interface, tools, permissions,
  memory, stopping points.</p></article>
  <article class="ccard"><h3>Model</h3><p>Who interprets and proposes actions. Can be swapped inside the same agent,
  sometimes per task.</p></article>
  <article class="ccard"><h3>Provider</h3><p>Who serves the model, and under which data, retention and
  availability policy.</p></article>
  <article class="ccard"><h3>Billing</h3><p>Subscription, pay per use, or the cost of your own
  infrastructure. It cannot be inferred from the licence.</p></article>
</div>

<h2 class="sec-h">What to ask</h2>
<p>These are the questions that decide adoption, in the order that usually eliminates candidates:</p>
<ol class="path-steps">
  <li><strong>Where does my data pass?</strong> Local machine, vendor cloud, model provider, third
  parties.</li>
  <li><strong>Which permissions does it ask for?</strong> Files, terminal, browser, credentials — the attack
  surface that risk frameworks and agent security sheets address first
  [[cite:nist-2023-ai-rmf,owasp-agent-security|risk]].</li>
  <li><strong>Does it stop?</strong> Is there confirmation before irreversible action, and a cost cap?</li>
  <li><strong>What is recorded?</strong> Per-step log, artefacts, the ability to reconstruct what was
  done.</li>
  <li><strong>Does it support standard skills and tools?</strong> Or is every extension proprietary?</li>
  <li><strong>What does a real task cost?</strong> Software, model and infrastructure added up.</li>
  <li><strong>Who answers when it fails?</strong> Support, contract, community — and the person who signs
  off the result.</li>
  <li><strong>When was it verified?</strong> Every record needs a date. Without a date, it is
  advertising.</li>
</ol>

<h2 class="sec-h">Agents that exist today</h2>
<p>Criteria without examples decide nothing. The five below cover the types a researcher meets first, each
with the fact that changes the choice: where it runs and how it takes instructions. Verified against each
project's official pages on <strong>4 December 2026</strong>.</p>

<ul class="agent-list">
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/hermes.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://hermes-agent.nousresearch.com/" rel="noopener">Hermes Agent</a></strong><span class="agent-meta">MIT · terminal and chats</span></p>
    <p>From Nous Research. Runs in the terminal and lives on Telegram, Discord and Slack. It has its own
    skill system — folders with <code>SKILL.md</code> — and also reads <code>AGENTS.md</code>.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/openclaw.svg" alt="" width="24" height="24" decoding="async"><strong><a href="https://openclaw.ai/" rel="noopener">OpenClaw</a></strong><span class="agent-meta">MIT · chats and own machine</span></p>
    <p>An open assistant that runs on your computer and shows up in your conversations. Extended through
    tools, skills and plugins.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/claude-code.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://claude.com/product/claude-code" rel="noopener">Claude Code</a></strong><span class="agent-meta">Commercial · terminal and IDE</span></p>
    <p>From Anthropic. Uses the same folder-based skill format with <code>SKILL.md</code> this site follows —
    it is usually the reference against which compatibility is measured.</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/codex.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://developers.openai.com/codex/" rel="noopener">Codex CLI</a></strong><span class="agent-meta">Apache-2.0 · terminal</span></p>
    <p>From OpenAI. Project instructions enter through <code>AGENTS.md</code>: the skill becomes text inside
    those instructions, and the scripts stay out [[cite:openai-codex-agents-md|documentation]].</p>
  </li>
  <li>
    <p class="agent-head"><img class="agent-ico" src="{rel}assets/img/agents/gemini-cli.png" alt="" width="24" height="24" decoding="async"><strong><a href="https://geminicli.com/" rel="noopener">Gemini CLI</a></strong><span class="agent-meta">Apache-2.0 · terminal</span></p>
    <p>From Google. Persistent context through <code>GEMINI.md</code>, plus reusable custom
    commands [[cite:google-gemini-cli-gemini-md|documentation]].</p>
  </li>
</ul>

<p class="agent-nota">Click a name to open the project’s official site. The icons are each project’s own official asset, reproduced for identification only.</p>

<p>Cline, Aider, Continue, Goose and OpenHands are other open harnesses; they are not listed here because we
have not yet checked each one's documentation for this date.</p>

<p>There is reason to distrust ready-made comparisons: the numbers in circulation measure different task
sets, with different success criteria, and rarely state cost per completed task
[[cite:kapoor-2024-agents-matter|critique]]. An inventory of deployed agents, with declared fields for
autonomy, architecture and safety, is a better starting point
[[cite:staufer-2025-agent-index|inventory]].</p>

<div class="callout">
  <p><strong>What this page still leaves out.</strong> Performance, cost per task and comparative quality.
  That would require measuring on your task, with your data — and someone else's aggregate number is no
  substitute for your own verification. What this page gives is the map: what is an agent, what is a model,
  and what to ask before installing any of them.</p>
</div>

<h2 class="sec-h">Warning signs</h2>
<div class="compare">
  <div class="compare-col">
    <h3>“Fully autonomous”</h3>
    <p>Without saying under which permissions, with which limit and with which record. Autonomy without a
    declared limit means unmapped risk.</p>
  </div>
  <div class="compare-col">
    <h3>“Open source” as a cost argument</h3>
    <p>Open software can require a GPU, a paid API and hours of configuration. Real cost includes
    operation.</p>
  </div>
</div>
<div class="compare">
  <div class="compare-col">
    <h3>A single benchmark</h3>
    <p>One aggregate number hides the distribution. For research, what matters is performance on your task,
    with your data and your verification.</p>
  </div>
  <div class="compare-col">
    <h3>No date</h3>
    <p>Tools can change version quickly. A record without a verification date is not information, it is the
    author's memory.</p>
  </div>
</div>

<p>Once chosen, the path is to <a href="{using}">install and use it</a> — or return to
<a href="{rel}{entenda_limites}">limits</a>, if the decision involves third-party data.</p>
""",
}

# ---------------------------------------------------------------------------
# 7. Limites e responsabilidade
# ---------------------------------------------------------------------------
BODY["entenda_limites"] = {
"pt": """
<p class="lede-strong">Um agente não sabe o que não sabe, não avisa quando está improvisando e não assina o
que produz. Essas três frases resumem por que a responsabilidade continua sendo humana.</p>

<h2 class="sec-h">Riscos que aparecem na prática</h2>
<div class="cgrid">
  <article class="ccard"><h3>Alucinação</h3><p>Referência, número ou citação plausível e inexistente.
  Detecção: conferir na fonte primária, sempre.</p></article>
  <article class="ccard"><h3>Erro silencioso</h3><p>A tarefa termina com aparência de sucesso e resultado
  errado. Detecção: verificação independente, não a palavra do próprio agente.</p></article>
  <article class="ccard"><h3>Custo descontrolado</h3><p>Ciclo que não converge consumindo requisições pagas.
  Mitigação: teto por tarefa, definido antes.</p></article>
  <article class="ccard"><h3>Vazamento de dados</h3><p>Conteúdo sensível enviado a provedor sem base legal.
  Mitigação: saber onde os dados passam e com que retenção.</p></article>
  <article class="ccard"><h3>Dependência de fornecedor</h3><p>Procedimentos presos a uma interface que muda.
  Mitigação: método em formato aberto e legível.</p></article>
  <article class="ccard"><h3>Irreprodutibilidade</h3><p>Mesma instrução, resultados diferentes, sem registro
  do que mudou. Mitigação: log, versão, ambiente declarado.</p></article>
</div>

<h2 class="sec-h">Human-in-the-loop, concretamente</h2>
<p>A expressão virou selo. Na prática, significa quatro decisões reservadas a pessoas:</p>
<ol class="path-steps">
  <li><strong>Definir o objetivo</strong> — o que conta como sucesso, e o que está fora do escopo.</li>
  <li><strong>Autorizar o irreversível</strong> — apagar, publicar, enviar, pagar.</li>
  <li><strong>Julgar o resultado</strong> — aceitar, corrigir ou descartar, com critério declarado.</li>
  <li><strong>Assinar</strong> — assumir a autoria do que sai com o nome de alguém.</li>
</ol>
<p>A recomendação de reservar decisões a pessoas não é retórica de governança: é o que os quadros de risco e
as diretrizes de interação humano–IA prescrevem, com o mesmo vocabulário de supervisão, registro e
responsabilização [[cite:nist-2023-ai-rmf,amershi-2019-guidelines|risco]]. O mesmo vale para a
prestação de contas: auditoria de sistema só funciona quando há registro de decisão e um responsável
nomeado [[cite:raji-2020-accountability|responsabilização]].</p>

<div class="callout">
  <p><strong>Para um projeto acadêmico, a regra é simples.</strong> O agente pode produzir o artefato, mas
  ferramentas de IA não atendem aos critérios de autoria acadêmica: a responsabilidade pelo conteúdo permanece
  de pessoas identificáveis [[cite:cope-2023-authorship-ai|autoria]]. A cadeia termina numa pessoa, com registro
  do que foi delegado e do que foi verificado.</p>
</div>

<h2 class="sec-h">O que declarar ao usar um agente</h2>
<p>Três registros que qualquer trabalho sério precisa guardar: <strong>o que foi delegado</strong> (tarefa e
ferramentas), <strong>o que foi verificado</strong> (como e por quem) e <strong>o que não foi</strong> (limites
conhecidos). É o mesmo padrão que o <a href="{catalogue}">catálogo</a> exige de cada skill.</p>

<h2 class="sec-h">Riscos específicos de pesquisa</h2>
<div class="compare">
  <div class="compare-col">
    <h3>Fonte fabricada</h3>
    <p>Uma referência que parece perfeita e não existe. Verificação: buscar o DOI ou o registro na base
    primária, não no texto gerado [[cite:walters-wilder-2023|evidência]].</p>
  </div>
  <div class="compare-col">
    <h3>Método inventado</h3>
    <p>Procedimento plausível que não foi validado. Verificação: comparar com a literatura da área e com o
    que o próprio pacote documenta.</p>
  </div>
</div>

<p>Se a decisão é adotar, volte a <a href="{rel}{entenda_escolha}">escolher um agente</a>; se o objetivo é
publicar um procedimento, comece por <a href="{contribute}">contribuir</a>.</p>
""",
"en": """
<p class="lede-strong">An agent does not know what it does not know, does not warn you when it is
improvising, and does not sign what it produces. Those three sentences sum up why responsibility stays
human.</p>

<h2 class="sec-h">Risks that show up in practice</h2>
<div class="cgrid">
  <article class="ccard"><h3>Hallucination</h3><p>A plausible reference, number or quotation that does not
  exist. Detection: check the primary source, always.</p></article>
  <article class="ccard"><h3>Silent error</h3><p>The task ends looking successful with a wrong result.
  Detection: independent verification, not the agent's own word.</p></article>
  <article class="ccard"><h3>Runaway cost</h3><p>A loop that does not converge while consuming paid
  requests. Mitigation: a per-task cap set in advance.</p></article>
  <article class="ccard"><h3>Data leakage</h3><p>Sensitive content sent to a provider without a legal basis.
  Mitigation: know where data passes and with what retention.</p></article>
  <article class="ccard"><h3>Vendor lock-in</h3><p>Procedures trapped in an interface that changes.
  Mitigation: method kept in an open, legible format.</p></article>
  <article class="ccard"><h3>Irreproducibility</h3><p>Same instruction, different results, no record of what
  changed. Mitigation: log, version, declared environment.</p></article>
</div>

<h2 class="sec-h">Human-in-the-loop, concretely</h2>
<p>The phrase became a badge. In practice it means four decisions reserved for people:</p>
<ol class="path-steps">
  <li><strong>Set the goal</strong> — what counts as success, and what is out of scope.</li>
  <li><strong>Authorise the irreversible</strong> — delete, publish, send, pay.</li>
  <li><strong>Judge the result</strong> — accept, correct or discard, against a declared criterion.</li>
  <li><strong>Sign</strong> — take authorship of what goes out under someone's name.</li>
</ol>
<p>Reserving decisions for people is not governance rhetoric: it is what risk frameworks and human–AI
interaction guidelines prescribe, in the same vocabulary of oversight, logging and
accountability [[cite:nist-2023-ai-rmf,amershi-2019-guidelines|risk]]. The same holds for
accountability: auditing a system only works when decisions are logged and someone is named responsible
[[cite:raji-2020-accountability|accountability]].</p>

<div class="callout">
  <p><strong>For an academic project the rule is simple.</strong> The agent may produce the artefact, but AI
  tools do not meet the criteria for academic authorship: responsibility for the content stays with
  identifiable people [[cite:cope-2023-authorship-ai|authorship]]. The chain ends at a person, with a record of
  what was delegated and what was verified.</p>
</div>

<h2 class="sec-h">What to declare when using an agent</h2>
<p>Three records any serious work must keep: <strong>what was delegated</strong> (task and tools),
<strong>what was verified</strong> (how and by whom) and <strong>what was not</strong> (known limits). It is
the same standard the <a href="{catalogue}">catalogue</a> requires from every skill.</p>

<h2 class="sec-h">Risks specific to research</h2>
<div class="compare">
  <div class="compare-col">
    <h3>Fabricated source</h3>
    <p>A reference that looks perfect and does not exist. Verification: look up the DOI or the record in the
    primary database, not in the generated text [[cite:walters-wilder-2023|evidence]].</p>
  </div>
  <div class="compare-col">
    <h3>Invented method</h3>
    <p>A plausible procedure never validated. Verification: compare with the field's literature and with what
    the package itself documents.</p>
  </div>
</div>

<p>If the decision is to adopt, go back to <a href="{rel}{entenda_escolha}">choosing an agent</a>; if the goal
is to publish a procedure, start by <a href="{contribute}">contributing</a>.</p>
""",
}

# ---------------------------------------------------------------------------
# 8. Glossário
# ---------------------------------------------------------------------------
# (termo, definição, exemplo, "não confundir com", âncora de conceito relacionado)
VERBETES = {
"pt": [
 ("Agente", "Sistema que usa um modelo para interpretar objetivos, decidir passos, acionar ferramentas, manter estado e verificar resultados.",
  "Um programa que baixa artigos de uma base, extrai as referências e grava a planilha.", "chatbot", "entenda_agentes"),
 ("API", "Interface pela qual um programa solicita dados ou ações a outro sistema, com formato e regras definidos.",
  "Consultar a lista de obras de um autor numa base bibliográfica.", "MCP", "entenda_anatomia"),
 ("Autonomia", "Capacidade de escolher e executar passos dentro de limites definidos antes, não ausência de controle.",
  "Rodar até 20 passos sem perguntar, parando para confirmar qualquer exclusão.", "independência total", "entenda_limites"),
 ("Benchmark", "Conjunto padronizado de tarefas usado para comparar sistemas, sempre vinculado a um método de avaliação.",
  "Uma suíte de perguntas com respostas conferidas para medir acerto.", "validação científica", "entenda_escolha"),
 ("Chamada de ferramenta", "Ato pelo qual o agente aciona uma operação externa e recebe de volta um resultado ou erro.",
  "Abrir um arquivo no disco e receber seu conteúdo.", "resposta do modelo", "entenda_funciona"),
 ("Contexto", "Conjunto de informação disponível ao modelo numa interação: instruções, histórico, trechos recuperados.",
  "O texto da skill carregado antes da tarefa começar.", "memória", "entenda_anatomia"),
 ("Guardrail", "Regra que restringe o que o agente pode fazer, imposta pelo sistema e não apenas pedida em texto.",
  "Bloquear escrita fora de um diretório específico.", "instrução", "entenda_limites"),
 ("Harness", "Infraestrutura que envolve o modelo e o transforma em parte de um sistema operacional: ferramentas, estado, permissões, ciclos, verificações.",
  "O programa que decide quando o agente chama uma ferramenta e quando para.", "modelo", "entenda_anatomia"),
 ("Human-in-the-loop", "Arranjo em que uma pessoa precisa aprovar, corrigir ou assinar etapas do trabalho do agente.",
  "Confirmação humana antes de publicar um repositório.", "automação total", "entenda_limites"),
 ("IA generativa", "Família de sistemas que produzem conteúdo novo — texto, imagem, código — a partir de padrões aprendidos.",
  "Gerar um resumo a partir de um conjunto de artigos.", "IA preditiva", "entenda_agentes"),
 ("Inferência", "A execução do modelo para produzir uma resposta; é o que se cobra por uso.",
  "Cada resposta do modelo é uma inferência.", "treinamento", "entenda_escolha"),
 ("Instrução de sistema", "Texto que define papel, regras e limites do agente, aplicado antes da mensagem da pessoa.",
  "“Nunca escreva fora do diretório de trabalho.”", "prompt do usuário", "entenda_anatomia"),
 ("Janela de contexto", "Quantidade máxima de informação que o modelo consegue considerar numa única execução.",
  "Um modelo com janela grande consegue ler um livro inteiro de uma vez.", "memória permanente", "entenda_anatomia"),
 ("Licença", "Instrumento jurídico que define o que pode ser feito com o código ou o conteúdo.",
  "Uma licença permissiva permite uso comercial com atribuição.", "código aberto", "entenda_tipos"),
 ("Log", "Registro cronológico do que o sistema fez, com data, ação e resultado.",
  "Uma linha por arquivo baixado, com tamanho e status.", "relatório", "entenda_funciona"),
 ("MCP", "Protocolo padronizado para que agentes descubram e utilizem ferramentas, recursos e instruções de outros sistemas.",
  "Um servidor MCP que expõe uma biblioteca de referências ao agente.", "API", "entenda_anatomia"),
 ("Memória", "Informação conservada entre etapas ou entre sessões para manter continuidade.",
  "Lembrar que a tarefa já processou os anos de 2019 a 2023.", "janela de contexto", "entenda_anatomia"),
 ("Modelo", "Sistema treinado para interpretar e gerar conteúdo; a capacidade de raciocínio que o agente utiliza.",
  "Um modelo de linguagem acessível por API.", "agente", "entenda_anatomia"),
 ("Modelo de linguagem", "Modelo treinado em texto para prever e gerar sequências de tokens.",
  "O componente que redige a explicação final de um relatório.", "base de dados", "entenda_agentes"),
 ("Nuvem", "Execução em máquinas de terceiros, com dados saindo da máquina local.",
  "Rodar o agente num servidor do laboratório em vez do notebook.", "local", "entenda_tipos"),
 ("Prompt", "Texto de instrução dado ao modelo para orientar uma resposta.",
  "O pedido inicial que descreve a tarefa.", "skill", "entenda_anatomia"),
 ("Proveniência", "Registro da origem de um dado ou de uma afirmação, que permite rastreá-la até a fonte.",
  "Cada citação do relatório aponta para o DOI correspondente.", "referência bibliográfica", "entenda_limites"),
 ("Replicação", "Reprodução de um resultado por outra pessoa, em outro ambiente, com o mesmo método.",
  "Um terceiro roda a mesma skill e obtém a mesma tabela.", "repetição", "entenda_limites"),
 ("Skill", "Procedimento reutilizável, legível pelo agente, para realizar uma tarefa delimitada de forma verificável.",
  "Um pacote que descreve como fazer curadoria bibliográfica e como validar o resultado.", "agente", "entenda_anatomia"),
 ("Estado", "Informação sobre a situação atual da tarefa: o que já foi feito, o que falta, com que resultado.",
  "O agente sabe que já processou três dos cinco arquivos.", "memória de longo prazo", "entenda_funciona"),
 ("Token", "Unidade mínima de texto processada pelo modelo; serve de base para limite e preço.",
  "Uma página de texto corresponde a algumas centenas de tokens.", "palavra", "entenda_escolha"),
 ("Validação", "Verificação de que algo cumpre o que promete, com critério declarado e evidência.",
  "Rodar os testes do pacote e registrar a saída.", "teste estrutural", "entenda_limites"),
],
"en": [
 ("Agent", "A system that uses a model to interpret goals, decide steps, call tools, keep state and verify results.",
  "A program that downloads papers from a database, extracts references and writes the spreadsheet.", "chatbot", "entenda_agentes"),
 ("API", "An interface through which a program requests data or actions from another system, with defined format and rules.",
  "Querying an author's list of works in a bibliographic database.", "MCP", "entenda_anatomia"),
 ("Autonomy", "The ability to choose and execute steps within limits defined in advance — not the absence of control.",
  "Running up to 20 steps without asking, stopping to confirm any deletion.", "full independence", "entenda_limites"),
 ("Benchmark", "A standardised set of tasks used to compare systems, always tied to an evaluation method.",
  "A suite of questions with checked answers to measure accuracy.", "scientific validation", "entenda_escolha"),
 ("Context", "The information available to the model in one interaction: instructions, history, retrieved passages.",
  "The skill text loaded before the task begins.", "memory", "entenda_anatomia"),
 ("Context window", "The maximum amount of information the model can consider in a single run.",
  "A model with a large window can read a whole book at once.", "permanent memory", "entenda_anatomia"),
 ("Generative AI", "A family of systems that produce new content — text, image, code — from learned patterns.",
  "Generating a summary from a set of papers.", "predictive AI", "entenda_agentes"),
 ("Guardrail", "A rule that restricts what the agent may do, enforced by the system and not merely requested in text.",
  "Blocking writes outside a specific directory.", "instruction", "entenda_limites"),
 ("Hallucination", "A plausible statement, reference or number produced without support in any source.",
  "A citation with a real-looking DOI that does not resolve.", "estimate", "entenda_limites"),
 ("Harness", "The infrastructure around the model that turns it into part of an operating system: tools, state, permissions, loops, checks.",
  "The program that decides when the agent calls a tool and when it stops.", "model", "entenda_anatomia"),
 ("Human-in-the-loop", "An arrangement where a person must approve, correct or sign off stages of the agent's work.",
  "Human confirmation before publishing a repository.", "full automation", "entenda_limites"),
 ("Inference", "The model run that produces an answer; it is what usage is billed for.",
  "Every model response is one inference.", "training", "entenda_escolha"),
 ("Licence", "The legal instrument defining what may be done with the code or content.",
  "A permissive licence allows commercial use with attribution.", "open source", "entenda_tipos"),
 ("Local", "Running on the user's own machine. Local execution does not by itself keep data on the machine: the harness may still call cloud models and APIs.",
  "Running the agent on a laptop instead of a server.", "cloud", "entenda_tipos"),
 ("Log", "Chronological record of what the system did, with date, action and result.",
  "One line per downloaded file, with size and status.", "report", "entenda_funciona"),
 ("MCP", "A standardised protocol for agents to discover and use tools, resources and instructions from other systems.",
  "An MCP server exposing a reference library to the agent.", "API", "entenda_anatomia"),
 ("Memory", "Information kept across steps or sessions to preserve continuity.",
  "Remembering that the task already processed 2019 to 2023.", "context window", "entenda_anatomia"),
 ("Model", "A system trained to interpret and generate content; the reasoning capacity the agent uses.",
  "A language model reachable through an API.", "agent", "entenda_anatomia"),
 ("Prompt", "Instructional text given to the model to steer a response.",
  "The initial request describing the task.", "skill", "entenda_anatomia"),
 ("Provenance", "The record of where a datum or claim came from, allowing it to be traced to its source.",
  "Every citation in the report points to the matching DOI.", "bibliographic reference", "entenda_limites"),
 ("Replication", "Reproduction of a result by another person, in another environment, with the same method.",
  "A third party runs the same skill and obtains the same table.", "repetition", "entenda_limites"),
 ("Skill", "A reusable procedure, legible to the agent, for carrying out a bounded task in a verifiable way.",
  "A package describing how to curate references and how to validate the result.", "agent", "entenda_anatomia"),
 ("State", "Information about the current situation of the task: what was done, what remains, with what result.",
  "The agent knows it has processed three of five files.", "long-term memory", "entenda_funciona"),
 ("System instruction", "Text defining the agent's role, rules and limits, applied before the person's message.",
  "“Never write outside the working directory.”", "user prompt", "entenda_anatomia"),
 ("Token", "The minimal unit of text processed by a model; the basis for limits and pricing.",
  "A page of text is a few hundred tokens.", "word", "entenda_escolha"),
 ("Tool call", "The act by which the agent triggers an external operation and receives a result or an error.",
  "Opening a file on disk and receiving its content.", "model response", "entenda_funciona"),
 ("Validation", "Checking that something delivers what it promises, with a declared criterion and evidence.",
  "Running the package tests and recording the output.", "structural test", "entenda_limites"),
],
}
