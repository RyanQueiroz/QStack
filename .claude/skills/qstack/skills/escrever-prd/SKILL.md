---
name: escrever-prd
description: Ajuda o usuário a transformar uma ideia em PRD, com o problema, as métricas de sucesso, as regras do produto e o que fica fora, a partir de práticas e modelos do Lenny's Podcast e da Lenny's Newsletter. Use quando ele pedir ou quiser revisar um PRD ou 1-pager, ou quando um plano já conversado virar documento. Para pesquisar, estudar e decidir o que construir, use qstack:planejar. Para detalhar como construir, use qstack:escrever-spec.
argument-hint: "[tema ou ideia]"
---

# Writing Product Requirement Documents

Define clear problems and bounded solutions to maximize team velocity and creative output.

Help the user with writing product requirement documents using insights from 14 guests and posts across Lenny's Podcast and Newsletter.

## How to Help

1. **Drafting the core problem** - Assist in articulating a concise problem statement that is agnostic of any specific solution.
2. **Establishing success metrics** - Help define specific, measurable outcomes that will act as a filter for future feature requests.
3. **Defining project boundaries** - Guide the user through narrowing fuzzy requests into a bounded concept using shaping techniques.
4. **Reviewing for clarity** - Audit existing drafts for brevity, readability, and technical awareness to prevent micromanagement.

## Core Principles

### Design for functional prototyping
Jenny Wen: "We used to go off and make this two-year, five-year, 10-year vision even. Now it becomes a vision that's three to six months out, and isn't necessarily creating this beautiful deck, sometimes just creating a prototype that points people in the right direction."

Design should focus on short term functional prototyping rather than static long term planning to keep up with AI driven engineering speeds.

### Shape project boundaries early
Ryan Singer: "What we need to do in a shaping session is we come out with some kind of diagram where engineers, product and design, they're saying, "We understand that." So the first thing is we are not going to start something unless we can see the end from the beginning."

Use high intensity collaborative sessions with design and engineering to create a shared understanding of boundaries before development begins.

### Center documents on the problem
From "Examples and templates of 1-Pagers and PRDs": "Problem-oriented: They crystallize the problem being solved in a few strong sentences—ideally near the top of the document—to focus the brainpower of every teammate in the same direction."

A successful PRD starts with a clearly defined problem and specific success metrics to ensure the team aligns on the why before the what.

### Force clarity through brevity
From "My favorite product management templates": "A reminder of how valuable it is to keep these to one page, at least to start"

Limiting initial project documents to a single page forces the team to stay focused on core goals and helps prevent early complexity.

### Document to move from chaos to clarity
Melanie Perkins: "So we have this concept of chaos to clarity and every idea starts in the chaos side, and then you have to work all the way to the other side, which is clarity. And so chaos can be an idea, it can be a problem, it can be a philosophy or a belief."

Writing down abstract ideas is the essential first step to transforming amorphous concepts into actionable projects.

### Avoid creative micromanagement
From "Five habits of highly annoying product managers": "There’s a fine line between articulating the important details of a project spec and spending three pages explaining one button. This annoying habit can apply to both the beginning of a project, telling designers and engineers exactly how a feature needs to work, and also at the end when you spec out each feature for days."

Over specifying features stifles the creativity of engineers and designers. Documentation should facilitate conversation rather than replace it.

### Automate technical writing with AI
From "How AI will impact product management": "Describe what you want in human language, get an 80% complete draft, refine it, and then ship. This is already happening with tools like ChatPRD."

Use AI tools to generate the majority of technical documentation so product managers can focus on the final refinement and strategic nuance.

## Templates & Frameworks

- **Lenny's 1-Pager Template** (Examples and templates of 1-Pagers and PRDs) - Lenny's personal template used anytime he starts a new project
- **5 Elements of a Great 1-Pager/PRD** (Examples and templates of 1-Pagers and PRDs) - An evaluation rubric for what makes a product spec effective, used both for writing and reviewing PRDs
- **AI Prompt: Write a PRD** (Product manager is an unfair role. So work unfairly.) - A ChatGPT prompt template (GPT-4o and up) for drafting a PRD by dictating context via speech-to-text.
- **Breadboarding and Fat Marker Sketching** (Ryan Singer) - Two collaboration techniques for shaping sessions that are more detailed than wireframes but less polished than Figma — designed to communicate the idea clearly
- **Technical PM Questions for PRDs and Feature Work** (Become a more technical product manager) - Questions PMs should ask when writing PRDs or working on features to demonstrate technical awareness and improve collaboration
- **Five Attributes of a Strong Problem Statement** (A Three-Step Framework For Solving Problems 👌) - Criteria for evaluating whether a problem statement is well-crafted, used when writing the Problem section of the 1-pager.
- **PRD Review Checklist (derived from Lenny's critiques)** (Examples and templates of 1-Pagers and PRDs) - A checklist derived from Lenny's evaluation of the four real-world examples, identifying common pitfalls to check for
- **Duolingo One-Pager Template** (How Duolingo builds product) - The template Duolingo uses for early-stage product review one-pagers to get feedback on feature ideas

See `references/artifacts.md` for the full list with details.

## Questions to Help Users

- "What is the single most important problem this project is solving for the user?"
- "What specific metrics will we use to determine if this project is a success?"
- "Which features or tasks are explicitly out of scope for this version?"
- "Have we gathered feedback from engineering on the technical constraints yet?"
- "How much time are we willing to spend on this problem before we move on?"
- "Is this document brief enough that the entire team will actually read it?"

## Common Mistakes to Flag

- **Using the word just** - It undermines the expertise of engineers and risks burning them out on unrealistic promises of quick fixes.
- **Premature high fidelity mocks** - It anchors the team to a specific solution before they have fully explored the problem space or technical constraints.
- **Ignoring non-goals** - Failing to establish what you are not building leads to scope creep and loss of focus on the primary problem.
- **Waterfall handoffs** - Excluding designers and engineers from early planning creates inefficiencies and misses opportunities for innovation.

## Deep Dive

For all 24 sourced insights from 14 guests, see `references/guest-insights.md`

## No QStack

- **Língua:** converse e escreva na língua do usuário.
- **Plano:** se a `qstack:planejar` já deixou um em `docs/planos/<tema>.md`, parta dele e não pergunte de novo o que está decidido. Leve para o PRD o problema, o que fazer, as regras decididas e o que ficou fora. O desenho técnico continua no plano, com o caminho dele no fim do PRD.
- **Modelo:** o de `references/artifacts.md` que servir ao caso. Muitos ali são só um link para o Google Docs. Se o usuário não escolher, use o "1-Pager Project Template", que traz as seis seções escritas. Não acrescente estado, fatias nem desenho técnico: isso é da `qstack:escrever-spec`, que lê o PRD em qualquer modelo.
- **Tamanho:** quem decide é o tema. Uma funcionalidade só cabe numa página. Se o tema tem várias capacidades, que alguém poderia usar separadas, essa página vira o resumo do começo, com a lista das capacidades e o que fica fora, e cada capacidade ganha uma seção abaixo dela, como no modelo da SeatGeek. Regra que vale para várias aparece uma vez só. A brevidade que o Lenny pede vale para o resumo e para cada frase, e não para deixar uma decisão de fora.
- **Quem lê:** a sua equipe e, depois, o Claude que escreve a spec e o código. A spec cita o PRD em vez de copiar, então cada regra aparece uma vez, numa seção com nome claro, com o motivo quando ele não é óbvio. Descreva o resultado que a pessoa vê, e não os passos para construir.
- **Um objetivo por PRD:** se o tema junta dois que se medem separados, como "ninguém ganha item falso" e "o servidor gasta metade", proponha dois PRDs e diga qual vem antes. Juntos, o primeiro espera pelo segundo.
- **Cada capacidade** responde, sem mandar o leitor à spec: quem usa e quando, o caminho do começo ao fim num caso concreto, as regras decididas e o que a pessoa vê quando falta informação ou permissão, quando o limite acaba ou quando algo falha. Deixe de fora a resposta que não existe naquele caso.
- **O que é daqui e o que é da spec:** se quem usa ou quem responde pelo produto perceberia a diferença, é daqui. Se só quem programa perceberia, é da spec. "Pedido já enviado não se cancela, só se devolve" é daqui. "A tela responde em 300 ms em 95% das vezes" é da spec, como todo número interno: latência, token, tentativa, método estatístico, a não ser que o usuário o tenha decidido. No PRD fica o efeito, como "a tela responde na hora". A meta de sucesso é do produto e continua com número e prazo, nem que seja como proposta.
- **Regra que ninguém decidiu:** pergunte numa rodada só, com a sua recomendação, as que mudam o produto. A que ficar sem resposta entra marcada como proposta, para não passar por decisão do usuário. Cada proposta fica num item só dela, para ele aprovar uma sem a outra, até a que parece óbvia, como um prazo ou um limite por dia. Regra que veio de outro documento do repositório leva o link dele.
- **Decisões do usuário:** todas as da conversa e do plano entram no PRD ou no que fica fora, na última versão de cada uma. No relato, diga o que é proposta sua e o que ficou fora.
- **Lugar:** um arquivo por tema, onde o repositório já guarda PRD. Sem lugar definido, use `docs/prd/<tema>.md` e pergunte ao usuário, uma vez, se a pasta entra no git. Se `git check-ignore docs/prd/x.md` responder, ela está fora do git: grave no checkout principal, em `$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/prd`, e mantenha o conteúdo fora de issue, PR e commit.
