# 15 — Identidade Visual ApeX

> **ApeX Plataforma de Cursos Livres** · Documento 15 · v1.2 · 30/12/2026 · Status: **marca única ApeX decidida (Q-06, ADR-012); pendente de busca de marca (INPI) e de validação do dono da marca**
> Arquivos: [`brand/`](brand/) — símbolo em SVG ([`assets/`](brand/assets/)), [`tokens.css`](brand/tokens.css), [`tokens.json`](brand/tokens.json), [`brandboard.html`](brand/brandboard.html)
> Fonte da marca: [`docs/brand/README.md`](../brand/README.md) e [`ApeX-Brandbook-v1.0.pdf`](../brand/ApeX-Brandbook-v1.0.pdf) (Manual de Identidade Visual v1.0, 2026)

> **O que mudou na v1.2.** A v1.0 deste documento propunha uma "família compatível" com a ApeX: fundo claro, índigo como cor principal, fonte Sora e a grafia "APEX". A decisão **Q-06 (28–30/12/2026)** foi usar **a mesma marca ApeX**. Por isso este documento **volta** ao fundo carbono, às superfícies grafite, ao laranja reservado à ação e à fonte de títulos Space Grotesk, e **unifica a grafia em "ApeX"**. Índigo, Névoa e Sora foram retirados. O brandboard privado publicado antes (com índigo) está **desatualizado** e não deve ser compartilhado.

## 1. Contexto e decisões

| Decisão | Escolha | Motivo | Estado |
|---|---|---|---|
| **Nome** | **ApeX Plataforma de Cursos Livres** (nome completo) · **ApeX** (uso corrente) · **ApeX Cursos Livres** (descritor em peças formais) | Nome pedido pelo patrocinador, agora com a grafia da marca existente | Definido |
| **Relação com a marca "ApeX" existente** | **Mesma marca.** Paleta, tipografia e sistema de interface do brandbook v1.0, sem variações próprias | Decisão Q-06; evita manter duas marcas e dois registros | **Decidido (ADR-012)** |
| **Grafia** | **ApeX** (A e X maiúsculos, "pe" minúsculo). Em texto corrido e em nomes de produto: "ApeX Tutor", "ApeX Pass". Identificadores técnicos (arquivos, variáveis, domínios, `--apx-*`) seguem em minúsculas | A grafia do brandbook é "ApeX"; a v1.0 deste documento usava "APEX" | **Confirmado pelo patrocinador em 31/12/2026.** Reversível: se o dono da marca preferir outra grafia, troca-se em um lugar só |
| **Conceito** | **Ápice**: o ponto mais alto de competência. O símbolo une a letra **A** a um vetor ascendente que ultrapassa o próprio ápice; o travessão âmbar marca a transição e o ponto no topo representa a medida exata do potencial | Texto do brandbook v1.0 | Definido (brandbook) |
| **Posicionamento visual** | **Premium escuro** com acentos laranja: alta performance, precisão técnica nos dados, vanguarda | Brandbook v1.0 | Definido (brandbook) |
| **Tagline** | **"Seu ápice começa aqui."** | Curta, promissora sem prometer resultado | Proposta |

> ⚠️ **Risco de marca (R-10):** "Apex/ApeX" é um nome **muito comum**, inclusive em software e tecnologia, e a marca já é usada pelo produto de RH deste repositório. Com a decisão de marca única, a **busca de anterioridade no INPI deve ser feita para a marca como um todo**, e não só para a plataforma de cursos. **Nenhuma busca foi feita.** Antes de investir em domínio, mídia ou registro, consultar as classes **9** (software), **35** (comércio/publicidade), **41** (educação) e **42** (SaaS/tecnologia), idealmente com advogado de propriedade intelectual. A decisão de marca única também significa que uma colisão encontrada afeta **os dois produtos**. Disponibilidade de domínio e de perfis em redes **não foi verificada**; `apexcursoslivres.com.br` é só uma ideia a conferir no Registro.br.

> **Risco de posicionamento (a validar com o dono da marca):** o brandbook posiciona a ApeX como "Behavioral Intelligence" para RH. A plataforma de cursos usa a mesma marca com outro descritor ("Plataforma de Cursos Livres"). Isso reaproveita reconhecimento, mas pode confundir quem conhece só um dos produtos. Quando houver pesquisa com clientes (G0), vale perguntar se o descritor basta.

## 2. Arquitetura de marca

```text
ApeX Plataforma de Cursos Livres        ← marca-mãe (produto: a plataforma)
├── ApeX Pass            assinatura do catálogo
├── ApeX Certificados    emissão e verificação pública
├── ApeX Tutor           tutor de IA do aluno
├── ApeX Studio          criação de cursos com IA (instrutor)
├── ApeX Radar           analytics conversacional (gestão)
├── ApeX Vendas          assistente comercial de IA
├── ApeX Guardian        compliance (interno; aparece ao instrutor como "Verificação de conformidade")
└── ApeX para Empresas   licenças corporativas (B2B)
```

Regra de nomenclatura: **"ApeX" + palavra funcional em português do Brasil, sem criar siglas novas**. Agentes de IA sempre exibem o selo **IA**.

**Clientes white-label (ADR-001).** Cada cliente da plataforma (empresa ou criador) pode ter **suas cores, logotipo e domínio** (RF-PLT-009). O tema do cliente troca **só** a cor de ação e o logotipo; a cor de ação do cliente passa pela mesma verificação de contraste da marca (ver comentário no topo de [`tokens.css`](brand/tokens.css)). Se a marca ApeX aparece nos ambientes dos clientes (por exemplo, "Feito com ApeX") ou não aparece, é **cláusula do contrato de licença (L-18)** e **ainda não foi decidido**.

## 3. Logotipo

### 3.1 Construção (do brandbook v1.0)

- **Símbolo:** a letra **A** em dois traços paralelos de cantos vivos (junta em ponta), um **traço ascendente** à direita do A (o vetor de crescimento), um **travessão âmbar** no A e um **ponto âmbar** no topo do traço. Cor: A e traço em **laranja `#FF6B00`**; travessão e ponto em **âmbar `#F59E0B`**.
- **Assinatura horizontal e vertical:** símbolo + palavra **"ApeX"** em Space Grotesk Bold, com **"Ape" em branco** (ou carbono sobre fundo claro) e **"X" em laranja**. No brandbook, a assinatura horizontal leva abaixo uma linha de descritor em JetBrains Mono com espaçamento largo; para esta plataforma o descritor é **"PLATAFORMA DE CURSOS LIVRES"**.
- **Monograma / favicon / launcher:** símbolo sobre um quadrado arredondado grafite (`#171717`) no brandbook. Os arquivos deste repositório usam fundo carbono `#020202` (ver 3.2).
- **Versão contorno (neon):** símbolo em traços finos, para uso sobre fotografias.

### 3.2 Versões e uso

| Arquivo | Uso |
|---|---|
| `assets/apex-symbol.svg` | Símbolo sólido, cores oficiais. Principal, sobre fundos escuros (e sobre claros, conforme o brandbook) |
| `assets/apex-symbol-outline.svg` | Contorno neon; sobre fotos ou imagens |
| `assets/apex-symbol-mono-ink.svg` | Uma cor, carbono `#020202`; documentos, carimbos e impressão em preto e branco |
| `assets/apex-symbol-mono-white.svg` | Uma cor, branco; sobre fundos coloridos ou escuros quando só uma cor é possível |
| `assets/apex-app-icon.svg` | Ícone de aplicativo / launcher (128 px, cantos 28) |
| `assets/apex-favicon.svg` | Navegador (32 e 16 px) |

- **Área de respiro:** margem mínima equivalente à altura do travessão âmbar em todos os lados (brandbook).
- **Tamanho mínimo:** **24 px de altura** (símbolo) e **96 px de largura** (assinatura horizontal) — brandbook.
- **Não fazer (brandbook):** alterar as cores oficiais ou aplicar degradês não previstos · rotacionar, distorcer, espelhar ou adicionar sombras duras · usar o logotipo laranja sobre fundo âmbar ou laranja (contraste insuficiente).

### 3.3 Como os arquivos foram feitos e o que não foi feito

Os seis SVGs **reproduzem a geometria vetorial do símbolo** contida no PDF do brandbook v1.0 (traços e coordenadas lidos do próprio PDF, não redesenhados). Foram **renderizados em Chromium** sobre fundos escuro e claro e conferidos contra a página do brandbook. Limites:

- **Os arquivos-fonte oficiais (Illustrator ou Figma) não estão no repositório.** Os SVGs devem ser **substituídos pelos arquivos oficiais** assim que o dono da marca os fornecer.
- **Não há SVG da assinatura (símbolo + "ApeX")**: as letras dependem da Space Grotesk Bold convertida em curvas, e esse vetor não está disponível. Até lá, a assinatura é montada com texto em Space Grotesk Bold ao lado do símbolo (como faz o [`brandboard.html`](brand/brandboard.html)).
- Os arquivos da v1.0 deste documento (símbolo Λ com ponto laranja, letras geométricas e variantes índigo) foram **removidos**.
- O ícone de aplicativo e o favicon deste repositório usam fundo carbono; o brandbook mostra o monograma sobre grafite. Se o dono da marca preferir o grafite, é uma troca de cor no SVG.

## 4. Cor

### 4.1 Paleta oficial (brandbook v1.0)

| Nome | Hex | Papel | Token |
|---|---|---|---|
| **Carbono Profundo** | `#020202` | Fundo principal, imersão e foco | `--apx-bg` (escuro) |
| **Grafite de Interface I** | `#0A0A0A` | Cartões e painéis | `--apx-surface` |
| **Grafite de Interface II** | `#171717` | Divisores, bordas, estado hover | `--apx-surface-2`, `--apx-line` |
| **Laranja Elétrico** | `#FF6B00` | **Ações primárias**, destaques, ícones ativos. **Reservado à ação.** Texto sobre laranja: `#020202` | `--apx-primary` |
| **Âmbar de Transição** | `#F59E0B` | Progresso intermediário e alertas suaves. **Nunca em botão primário** | `--apx-progress`, `--apx-warn` |
| **Branco Puro** | `#FFFFFF` | Texto corrido e alto contraste | `--apx-fg` (escuro) |
| **Vermelho de Alerta** | `#E5484D` | Erros e estados destrutivos | `--apx-bad` |

**Proporção de uso (brandbook):** 60% carbono · 20% grafite I · 8% grafite II · 7% laranja · 2% âmbar · 3% branco.

Cores **derivadas** para a plataforma (não constam do brandbook e dependem da validação do dono da marca): neutros `#9A9A9A`, `#5B5B5B` e `#3A3A3A` (texto secundário e bordas fortes), os tons claros do tema claro (`#F4F4F4`, `#ECECEC`, `#D8D8D8`, `#B8B8B8`) e os fundos de estado (`#2A1400`, `#2B1D04`, `#230E0F` no escuro; `#FFE8D4`, `#FFF1D6`, `#FDECEA` no claro). A escala completa está em [`tokens.css`](brand/tokens.css) e [`tokens.json`](brand/tokens.json), **gerados de uma única fonte** (`scripts/gen_tokens.py`).

### 4.2 Papéis semânticos (escuro = padrão / claro)

| Papel | Escuro (padrão) | Claro |
|---|---|---|
| Fundo / superfície / superfície 2 | `#020202` / `#0A0A0A` / `#171717` | `#F4F4F4` / `#FFFFFF` / `#ECECEC` |
| Texto / texto secundário | `#FFFFFF` / `#9A9A9A` | `#020202` / `#5B5B5B` |
| Ação / texto sobre ação | `#FF6B00` / `#020202` | `#FF6B00` / `#020202` |
| Texto de destaque (laranja como texto) | `#FF6B00` | `#A84300` |
| Progresso / alerta | `#F59E0B` (fundo `#2B1D04`) | `#A94C07` (fundo `#FFF1D6`) |
| Concluído / ativo | `#FF6B00` (fundo `#2A1400`) | `#A84300` (fundo `#FFE8D4`) |
| Erro | `#E5484D` (fundo `#230E0F`) | `#C0353A` (fundo `#FDECEA`) |
| Foco | `#FF6B00` | `#020202` |

**Estados** (brandbook): **laranja = concluído/ativo**, **âmbar = progresso intermediário**, **grafite = neutro**. Não há cor própria de "informação": informação usa texto e superfície neutros.

### 4.3 Contraste verificado (WCAG 2.2)

O gerador de tokens **calcula e exige** a razão de contraste de cada par de texto (≥ 4,5:1) e de cada par não textual (≥ 3:1) e **falha** se algum par ficar abaixo. Na versão atual: **19 pares de texto por tema (38 no total)**, mais 2 pares de foco por tema, todos aprovados. **Pior caso: 4,70:1 no tema escuro** (vermelho `#E5484D` sobre o fundo de erro `#230E0F`) e **4,82:1 no tema claro** (vermelho `#C0353A` sobre `#FDECEA`). Destaques:

| Par | Razão |
|---|---|
| Branco sobre carbono `#020202` | 20,75:1 |
| Texto secundário `#9A9A9A` sobre carbono | 7,37:1 |
| Carbono `#020202` sobre laranja `#FF6B00` (rótulo de botão) | 7,27:1 |
| Laranja `#FF6B00` como texto sobre carbono / sobre grafite I | 7,27:1 / 6,93:1 |
| Âmbar `#F59E0B` sobre grafite I | 9,22:1 |
| Texto `#020202` sobre `#F4F4F4` (tema claro) | 18,86:1 |
| Texto de destaque `#A84300` sobre branco (tema claro) | 6,06:1 |
| Foco laranja sobre carbono | 7,27:1 |

Para imprimir a tabela completa: `python3 scripts/gen_tokens.py --table`.

**Combinações que reprovam e estão proibidas:**

| Par | Razão | Regra |
|---|---|---|
| Laranja `#FF6B00` como **texto** sobre branco | 2,86:1 | No tema claro, texto laranja usa `#A84300` |
| Branco sobre laranja | 2,86:1 | O rótulo sobre laranja é sempre `#020202` |
| Laranja sobre âmbar, ou âmbar sobre laranja | muito baixo | Já vedado pelo brandbook |
| Preenchimento laranja contra o fundo claro `#F4F4F4` (limite do botão) | 2,60:1 | O rótulo identifica o controle (7,27:1), mas um botão laranja **isolado** sobre fundo claro deve levar borda de 1 px `#020202`. **Recomendação nossa, não consta do brandbook** |

### 4.4 Regras de uso

1. **Laranja só para ação** (botão primário, link de ação, ícone ativo, conclusão). Nunca decorativo.
2. **Âmbar para progresso e alerta suave**; nunca em botão primário.
3. **Estado nunca é só cor:** sempre cor + texto ou ícone.
4. **Sem degradês de marca** além do previsto no brandbook (barra de progresso âmbar → laranja).
5. **Tema escuro é o padrão da marca.** O tema claro existe para leitura longa (texto de aula, e-mail, certificado impresso) e preserva o laranja como cor de ação.
6. **Cliente white-label:** só a cor de ação e o logotipo mudam, e a cor nova deve passar nos mesmos testes de contraste.

### 4.5 Paleta para gráficos

Cores categóricas **para até 5 séries, tema escuro**, escolhidas por busca entre 16 candidatas, medindo a distância de cor (ΔE CIE76) **entre todos os pares**, na visão normal e simulando protanopia, deuteranopia e tritanopia (matrizes de Machado et al., 2009, severidade 1,0):

| Série | Hex | Contraste sobre grafite I `#0A0A0A` (≥ 3:1) |
|---|---|---|
| 1 Laranja (série de destaque) | `#FF6B00` | 6,93:1 |
| 2 Branco | `#FFFFFF` | 19,80:1 |
| 3 Verde | `#3DD68C` | 10,55:1 |
| 4 Violeta | `#B07CFF` | 6,76:1 |
| 5 Rosa | `#FF7AB6` | 8,21:1 |

**Pior distância entre qualquer par, em qualquer tipo de visão: ΔE ≈ 33,1 com 4 séries e ≈ 23,1 com 5.** Regras: **máximo 5 séries** (preferir 4); rótulo direto na linha ou barra sempre que possível; o laranja é a série que a pessoa deve olhar.

**Pendências e dúvidas desta paleta (a decidir com o dono da marca):** verde, violeta e rosa **não são cores da marca**, só cores de dados. Usar laranja como série contraria, em parte, "laranja reservado à ação"; aqui vale como "destaque". A **variante para o tema claro não foi definida nem testada** (a paleta índigo da v1.0 foi descartada). Os 3:1 de contraste foram verificados só no tema escuro.

## 5. Tipografia

| Nível | Fonte | Peso | Tamanho / entrelinha | Uso |
|---|---|---|---|---|
| **H1 / Display** | **Space Grotesk** (alternativa: Outfit) | 700 | 56–104 px / 1,05 em capas; `clamp(40–64 px)` na interface | Títulos de página e capas |
| **H2** | Space Grotesk | 700 | 32–40 px / 1,15 | Seções e cartões de destaque |
| **Corpo** | **Inter** | 400–600 | 15–17 px / 1,6 | Texto corrido, formulários, tabelas |
| **Dados** | **JetBrains Mono** | 500–700 | 12–34 px / 1,3 | KPIs, notas, códigos (certificado, pedido), marcas de tempo |
| **Sobretítulo** | JetBrains Mono | 500 | 12–13 px, espaçamento 0,3–0,4 em | Kickers e categorias |

As três famílias têm **licença livre (SIL OFL)** e são carregadas pelo Google Fonts, com pilha de *fallback* (`system-ui` etc.). Larguras de leitura de até ~65 caracteres e números tabulares onde há colunas. **Não verificado:** o carregamento das fontes no navegador do leitor; a pilha de *fallback* garante legibilidade se falhar.

## 6. Dispositivo gráfico

O brandbook v1.0 **não define** um padrão gráfico além do símbolo e do "fio laranja luminoso" citado nas ferramentas de produção (cenários 3D de iluminação escura). A proposta da v1.0 deste documento ("picos aninhados") foi **retirada**. Se o dono da marca quiser um padrão para capas de curso, certificados e estados vazios, o ponto de partida natural é o **traço ascendente do símbolo** repetido em linhas finas e baixa opacidade, **nunca sobre texto corrido**. **Não está desenhado.**

## 7. Interface (fundamentos)

| Item | Regra |
|---|---|
| **Raio** | **14–16 px** (brandbook, "rounded-xl"); 10 px em controles pequenos; 24 px em destaques |
| **Superfícies** | Grafite sobre carbono; bordas `#171717`; sombra apenas em camadas flutuantes (menus, diálogos) |
| **Botões** | Raio 14–16 px · texto `#020202` sobre laranja · **nunca âmbar em primário** · secundário em contorno grafite · terciário só texto |
| **Tags** | Laranja = concluído/ativo · Âmbar = progresso intermediário · Grafite = neutro |
| **Campo de entrada** | Foco sinalizado por **borda laranja + halo suave de 15% de opacidade** (`--apx-focus-halo`) |
| **Barra de progresso** | Transição **âmbar → laranja** indica a aproximação do ápice |
| **Espaço** | Base 4 px: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 |
| **Alvos de toque** | ≥ 44 px |
| **Movimento** | 120/200/320 ms; curva `cubic-bezier(0.2, 0.8, 0.2, 1)`; `prefers-reduced-motion` desliga |
| **Ícones** | Traço 1,75 px, cantos arredondados, grade 24 px (conjunto aberto, ex.: Lucide) |
| **Imagens** | Pessoas reais e diversas do Brasil, em situações de estudo ou trabalho; evitar banco de imagens genérico; texto alternativo sempre |

Componentes de referência (botões, tags, progresso, campo) estão no [`brandboard.html`](brand/brandboard.html).

## 8. Aplicações

### 8.1 Certificado (modelo)

O certificado é **impresso ou em PDF**, então usa a **aplicação em fundo claro** do brandbook (símbolo colorido, "Ape" em carbono e "X" em laranja) e o tema claro. Elementos **obrigatórios** (derivados do checklist `squads/education/checklists/mec-curso-livre-check.md` e das regras do Guardian):

1. Marca ApeX e **nome do certificado** ("Certificado de Conclusão" ou "de Participação").
2. Selo textual **"CURSO LIVRE"**.
3. Nome da pessoa, nome do curso e **carga horária**; data.
4. Texto: *"Este é um certificado de curso livre e não equivale a ensino regulamentado."*
5. **Código único + QR** para a página pública de verificação.
6. **Proibidos:** brasão/logotipo do MEC ou de órgãos públicos, expressões "reconhecido pelo MEC", "validade nacional", "diploma", e equivalência com graduação, pós ou técnico.

Em certificados de **clientes white-label**, o emissor e o logotipo são os do cliente (RF-PLT-009); o texto de curso livre e o código de verificação permanecem obrigatórios.

### 8.2 E-mail, redes e peças

- **E-mail:** fundo claro para leitura, cabeçalho com a assinatura (versão sobre fundo claro), corpo em 16 px, um botão de ação por e-mail, rodapé com CNPJ, endereço, **descadastro em um clique** e canal de atendimento.
- **Redes:** fundo carbono, símbolo no canto, uma frase de impacto em Space Grotesk, **um laranja por peça**. Cortes de aula com legenda.
- **Página de venda:** herói com promessa **sem garantia de resultado**, prova social verificada, garantia de 7 dias, preço final.

### 8.3 Identidade dos agentes de IA

| Agente | Avatar | Rótulo | Tom |
|---|---|---|---|
| ApeX Tutor | Símbolo em círculo grafite `#171717` | **IA** sempre visível | Paciente, socrático, cita a fonte |
| ApeX Vendas | Símbolo em círculo grafite `#171717` | **IA** + "Assistente virtual" | Claro, sem pressão, sem promessas |
| ApeX Studio / Guardian | Ícone de ferramenta (sem rosto) | "Assistente de IA" | Técnico, objetivo |

Sem avatares humanos fictícios e sem nomes de pessoa para agentes: evitar a impressão de que se fala com um humano. **Agentes que falam com menores** seguem as salvaguardas do Doc 08 §12 (sem persuasão comercial agressiva, sem coleta além do necessário).

## 9. Voz e tom

Português do Brasil, tratamento por **"você"**. Direta, precisa e calorosa, sem exagero. Dizemos o que acontece e o que fazer. **Não** prometemos resultado, **não** pressionamos e **não** sugerimos que o certificado vale mais do que vale.

| Diga | Evite |
|---|---|
| Você assistiu 62% do curso. Faltam 3 aulas. | Parabéns, campeão! Não pare agora!!! |
| Reembolso em até 7 dias, direto no painel. | Garantia total de sucesso. |
| Curso livre com certificado de conclusão. | Certificado reconhecido pelo MEC. |
| Não encontrei isso no curso. Quer falar com a equipe? | Desculpe, não entendi. |
| O Pix expirou. Gere um novo código para continuar. | Erro 504: falha na transação. |
| Faltam 12 vagas para esta turma. *(se for verdade)* | Últimas vagas! Corra! *(quando não é verdade)* |

## 10. Acessibilidade da marca

Contraste AA em todos os pares de tokens (§4.3, verificado pelo gerador) · foco visível (laranja sobre escuro, carbono sobre claro) · tema escuro e claro · `prefers-reduced-motion` · alvos de 44 px · texto alternativo no símbolo (`<title>`/`aria-label`: "ApeX") · estado nunca apenas por cor · paleta de gráficos testada para daltonismo no tema escuro (§4.5). **Fora do que foi testado:** leitor de tela, zoom de 200% e navegação por teclado nos componentes reais — são requisitos da implementação (RNF-ACC-01 a 03).

## 11. Entregáveis e pendências

| Entregável | Estado |
|---|---|
| Decisão de marca única (Q-06 / ADR-012) | ✅ decidido em 28–30/12/2026 |
| 6 arquivos SVG do símbolo (sólido, contorno, mono carbono, mono branco, ícone, favicon) | ✅ criados e renderizados — **reprodução da geometria do PDF; substituir pelos arquivos oficiais** |
| `tokens.css` e `tokens.json` (escuro padrão + claro) | ✅ gerados, consistentes e com contraste verificado |
| Brandboard (HTML) | ✅ refeito sobre os tokens da ApeX |
| Busca de anterioridade no INPI (classes 9, 35, 41, 42), **como marca única** | ⬜ **pendente** (B-02) |
| Verificação de domínio e perfis | ⬜ **pendente** |
| Arquivos-fonte oficiais do logotipo (Illustrator/Figma) e vetor da assinatura | ⬜ **a obter do dono da marca** |
| Descritor "Plataforma de Cursos Livres" e tagline aprovados pelo dono da marca | ⬜ a validar |
| Definir se a marca ApeX aparece nos ambientes de clientes white-label | ⬜ decidir com a cláusula do contrato de licença (L-18) |
| Variante da paleta de gráficos para o tema claro; aprovação das cores de dados | ⬜ a definir |
| Modelos de e-mail, redes e apresentação | ⬜ Fase 1–2 |
| Biblioteca de ilustrações/ícones e fotografia | ⬜ Fase 1–2 |
