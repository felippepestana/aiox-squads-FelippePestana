# 00 — Resumo Executivo

> **ApeX Plataforma de Cursos Livres** · Documento 00 · v1.2 · 30/12/2026 (v1.1: 15/12/2026; v1.0: 21/10/2026) · Status: **Rascunho; decisões do patrocinador de 28–30/12/2026 incorporadas, ainda sem ata (B-15)**
> Índice completo e comandos de regeneração: [README](README.md)

## 1. Em uma frase

A **ApeX** é uma plataforma brasileira de educação livre que **ensina, vende e opera quase sozinha**: vende cursos, trilhas, e-books, webinars, workshops ao vivo, mentorias, assinaturas, desafios, eventos, exames e licenças corporativas; usa **agentes de IA** para tutoria, criação de conteúdo, vendas, recuperação de receita, suporte e operação; e automatiza financeiro, fiscal, atendimento e compliance com aprovação humana onde a lei ou o risco exigem.

**Quem paga (decisão de 28–30/12/2026):** os primeiros clientes são **empresas e criadores de conteúdo**, juntos, na Fase 1. Eles usam a plataforma **com marca e domínio próprios (white-label)** e a ApeX cobra **licença de software** (empresas) e, talvez, **comissão** (criadores) — o modelo e o preço ainda estão abertos (Q-10). **Escolas ficam de fora por ora.** O aluno final continua sendo quem compra os cursos, mas **já não é o cliente da ApeX**.

## 2. Aviso sobre o site de referência

> 🟡 **O site `juntosnaescola.com.br` foi analisado só em parte (15/12/2026).** Em 21/10/2026 o ambiente bloqueou o domínio; depois de liberado, o levantamento (somente leitura, sem login, sem credenciais) mostrou que **o domínio serve o aplicativo de um fornecedor de SaaS white-label ("Franquia SaaS"), e não uma vitrine de cursos**. **A vitrine, o catálogo, os preços e os textos legais do *tenant* "Juntos na Escola" não foram observados.** Quase tudo o que se sabe são **alegações de marketing do fornecedor, não verificadas** ([Doc 02](02-juntos-na-escola-levantamento.md)).
>
> **O que mudou:** o benchmark ganhou um concorrente white-label com IA e CRM (Doc 01 §2.12); a pergunta Q-01 (operação própria × marketplace × white-label) ficou concreta; surgiram **5 candidatos a requisito** e uma lista de **alegações que a ApeX não reproduz** (MEC, superlativos, números sem fonte). **Decisão Q-07 (28–30/12/2026):** entram link público e incorporação de curso, *feeds* de catálogo e exportação SCORM; **audiobook e jogos por IA ficam para a Fase 4** (a fase exata é proposta desta especificação, a confirmar na ata). A contagem passou de 357 para **370 RFs**. **Continua aberto o endereço da vitrine real do *Juntos na Escola*** (B-01).
>
> O escopo da ApeX segue baseado na **pesquisa de outras plataformas** (Doc 01), com nível de evidência por item.

## 3. O que foi produzido

| Camada | Entregáveis | Tamanho |
|---|---|---|
| **Estratégia e produto** | Benchmark, visão, PRD, 370 requisitos funcionais, requisitos não funcionais, catálogo de 16 formatos | Docs 01–07 |
| **IA, vendas e operação** | 15 agentes de IA e governança, funis e venda automática, modelo operacional com workflows | Docs 08–10 |
| **Engenharia** | Arquitetura, 19 ADRs, 12 *spikes*, modelo de dados, API e eventos | Docs 11–13 + `sql/` + `api/` |
| **Experiência e marca** | Jornadas, telas e *wireframes*; identidade visual (marca única ApeX: símbolo, cores, tipografia, *tokens*) | Docs 14–15 + `brand/` |
| **Negócio e execução** | Jurídico/compliance, modelo financeiro, *go-to-market*, roadmap e backlog, QA | Docs 16–20 + `modelo-financeiro/` + `backlog/` |
| **Apoio** | Glossário, este resumo e o índice | Docs 21, 00, README |

**Em números:** 13 módulos · 18 épicos · **370 requisitos** (203 *Must*, 129 *Should*, 38 *Could*; **129 na Fase 1**) · 15 agentes de IA · 16 formatos de produto · **13 schemas / 124 tabelas** no banco (ainda sem domínios por *tenant*, planos e licenças — Doc 12 §9) · **81 histórias** no backlog da Fase 1 (**771 pessoas-dia**, 629 no núcleo da primeira venda) · 19 ADRs · 12 *spikes* · 10 perguntas de decisão (8 decididas, 2 abertas) · 17 ações da Fase 0.

**Marca (decisão Q-06):** **a mesma marca ApeX** já existente no repositório — fundo carbono, laranja reservado à ação, âmbar para progresso, Space Grotesk nos títulos — com a grafia unificada em "ApeX". O repositório traz o símbolo em SVG (geometria lida do PDF do brandbook; **substituir pelos arquivos oficiais**), *tokens* com contraste verificado pelo gerador e um *brandboard* em HTML. A versão anterior (índigo, Sora) foi retirada, e o *brandboard* privado publicado antes está desatualizado.

## 4. Decisões de arquitetura propostas (resumo)

- **Monólito modular** em TypeScript, **multi-tenant com RLS no Postgres**, agora **white-label comercial desde a Fase 1** (ADR-001), eventos por *outbox*, fornecedores atrás de *adapters* (ADR-002, 014).
- **Construir** o que diferencia (catálogo, aprendizagem, pedido/ledger, CRM-lite, workflow, IA); **comprar** o que é *commodity* (vídeo, ao vivo, e-mail, WhatsApp, fiscal) e, por decisão Q-09, **o login único, o checkout com divisão de pagamento (*split*) e o suporte (*helpdesk*)** — ADR-003, 004, 006. **Nenhum fornecedor foi escolhido.**
- **IA com gateway próprio** (orçamento, *kill switch*, redação de PII), RAG com **citação obrigatória e recusa**, agentes com níveis de autonomia **por ação** e caixa de aprovações (ADR-009).
- **Guardião de Compliance** como portão de publicação, **imposto no banco de dados**, não só na interface — barra "MBA", "pós-graduação", "diploma", "reconhecido pelo MEC", promessa de resultado e escassez falsa (ADR-016).
- **Reembolso incondicional de 7 dias** (ADR-013) e **menores com conta de responsável e verificação de idade além da autodeclaração** (ADR-010, decisão Q-02) — ambos dependem de revisão jurídica; o parecer B-03 é **pré-condição da primeira venda a menores**.

## 5. Conclusões que exigem atenção

1. **O escopo da Fase 1 não cabe em 17 semanas.** Depois da reestimativa para as decisões de 28–30/12/2026, o backlog soma **771 pessoas-dia** (antes 619): com 6 engenheiros são **~40 semanas** (~32 até a primeira venda; antes ~32 e ~25). Para 17 semanas seriam ~14 engenheiros. O roadmap total vai a **~101 semanas (~23 meses) até a Fase 4** (Doc 19). **O prazo da primeira venda aumentou ~7 semanas**; comprar login, *split* e suporte economiza só ~30 pessoas-dia (hipótese) frente a +182 de escopo novo. As alavancas (equipe maior, núcleo menor) estão no Doc 19 §5; **nenhuma é recomendada** por esta especificação.
2. **Estrutura da decisão em duas etapas.** O orçamento aprovado cobre **só a Fase 0** (6 semanas, ≈ R$ 144 mil com 4 pessoas — **equipe e valor de referência confirmados em 01/01/2027; o valor segue ilustrativo**). O núcleo de 6 engenheiros só começa se o portão **G0** mostrar que **empresas e criadores pagam** (H-07, H-08). Sem esse dado, o modelo financeiro **não pode** dizer se o negócio fecha: os cenários de 24 meses (curso de ticket baixo a tráfego pago frio, LTV/CAC de 0,1 a 0,8) **não representam a receita nova da plataforma** (licença e comissão) e servem de teste de estresse para os **clientes criadores**. **As premissas são hipóteses, não previsão** (Doc 17).
3. **Riscos jurídicos principais:** (a) **ECA Digital** (Lei 15.211/2025): criadores poderão vender a menores, o que exige verificação de idade além da autodeclaração e conta de responsável — parecer B-03 antes da primeira venda a menores (RJ-02); (b) **responsabilidade da plataforma por conteúdo e vendas dos criadores** e **papéis na LGPD** (RJ-13, RJ-15), que o contrato do criador (B-17) precisa dividir; (c) **enquadramento do *split* de pagamento** (RJ-14). Nada disso tem parecer de advogado.
4. **Risco de marca:** com a marca única, "ApeX" é nome comum e pode ter anterioridade no INPI nas classes 9, 35, 41 e 42, e uma colisão afetaria **os dois produtos**; **a busca ainda não foi feita** (RJ-05, B-02).
5. **Janela fiscal:** NFS-e nacional e reforma tributária (IBS/CBS) exigem contador desde a Fase 0. A receita passou a ser **licença de software** e, talvez, **comissão**, e o enquadramento muda conforme o caso — **Q-04 segue aberta** (RJ-09).

## 6. O que foi verificado — e o que não foi

| Item | Situação |
|---|---|
| Esquema SQL (`sql/001`, `002`) | ✅ Executado em PostgreSQL 16 efêmero; **33 de 33 verificações** passaram (RLS, FKs compostas, ledger, *append-only*, busca vetorial com ACL) |
| Contrato da API (`api/openapi.yaml`) | ✅ OpenAPI 3.1 validado por *linter* |
| Cores e contraste (Doc 15) | ✅ 38 pares de texto (19 por tema) mais o foco, calculados e exigidos pelo gerador de *tokens*; paleta de dados do tema escuro checada para daltonismo (tema claro **não** definido); símbolo conferido contra o PDF do brandbook |
| Modelo financeiro | ✅ Invariantes internos verificados a cada execução; **premissas não validadas** |
| Backlog × requisitos | ✅ Cobertura de 114/114 *Must* e 15/15 *Should* da Fase 1 (script). **As histórias novas e as economias de compra não passaram por revisão de engenharia** |
| Contagem de requisitos | ✅ Gerada por script, sem IDs duplicados ou lacunas |
| Diagramas Mermaid | Ver [README](README.md) §5 (status da validação) |
| Carregamento das fontes da marca (Space Grotesk/Inter/JetBrains Mono) em produção | ⬜ Não verificado |
| Textos legais e prazos regulatórios | 🟡/⬜ Pesquisados em fontes públicas, **sem parecer de advogado** — nível por item no Doc 16 |
| Anterioridade da marca (INPI), agora como marca única | ⬜ Não realizada |
| Preços de fornecedores e salários; economia das compras decididas em Q-09 | ⬜ Hipóteses; exigem cotação |
| Site de referência | 🟡 Parcial: app do fornecedor lido (somente leitura); vitrine do *tenant* **não** observada; nada testado |

## 7. Decisões do patrocinador e o que continua aberto

Decisões de **28 a 30/12/2026**, em resposta às perguntas de 15/12/2026. **Ainda não há ata** (B-15). Detalhe e reflexo em cada documento: Doc 04 §10.

| ID | Decisão | Estado |
|---|---|---|
| Q-01 | **White-label já na Fase 1** (ADR-001) | ✅ |
| Q-02 | **Criadores podem vender a menores na Fase 1**, com conta de responsável e verificação de idade além da autodeclaração; contrato do criador divide responsabilidades (EP-17 obrigatório; ADR-010) | ✅ — **parecer B-03 pendente** |
| Q-03 | Primeiros clientes: **empresas e criadores, juntos**; escolas fora por ora | ✅ |
| Q-04 | Regime tributário e CNAE (a receita vira licença e, talvez, comissão) | ⏳ **aberta** — depende de parecer de contador |
| Q-05 | **Orçamento só para a Fase 0** | ✅ |
| Q-06 | **Mesma marca ApeX**; grafia unificada; INPI como marca única | ✅ |
| Q-07 | Entram link público/embed, *feeds* de catálogo e SCORM; audiobook e jogos por IA ficam para a Fase 4 | ✅ — **vitrine real do *Juntos na Escola* ainda sem endereço** |
| Q-08 | **Português e real** na Fase 1, com textos, preços e moeda separados no código (ADR-019) | ✅ |
| Q-09 | **Fase 0 de 6 semanas**; depois núcleo com **6 engenheiros**, comprando login único, checkout com *split* e suporte; Docs 17 e 19 reestimados | ✅ — nenhum fornecedor escolhido |
| Q-10 | Modelo e preço da cobrança: licença × comissão *(nova)* | ⏳ **aberta** — validar na Fase 0 |

> **Confirmado pelo patrocinador em 31/12/2026:** "suporte" em Q-09 é **ferramenta de atendimento (*helpdesk*)**, e a grafia **"ApeX"** fica. **Confirmados em 01/01/2027:** a fase de cada item de Q-07 (link e incorporação na Fase 1; *feeds* e SCORM na Fase 2; audiobook e jogos por IA na Fase 4), a equipe de 4 pessoas da Fase 0 e o valor de referência de ≈ R$ 144 mil, que **segue ilustrativo** (B-13 fixa o orçamento). O rascunho da ata está em `atas/ata-01-decisoes-28-30-12-2026.md`.

## 8. Próximos passos (primeiras semanas)

1. **Registrar em ata** as decisões e **fechar as abertas** (B-15): Q-04 (contador), Q-10 (modelo de cobrança) e o endereço da vitrine (B-01). **Nem todas precisam fechar já:** o endereço da vitrine pode esperar e Q-10 pode esperar até o G0; o **critério numérico do G0** já foi definido em 01/01/2027 (a comissão de referência dos criadores foi deixada em aberto de propósito, junto com a Q-10) e a **busca no INPI** deve sair na semana 1 (Doc 04 §10.1).
2. **Encomendar** busca INPI como marca única (B-02), **parecer ECA Digital para venda a menores** (B-03), parecer fiscal (B-10) e as minutas de contrato — licença white-label com DPA e contrato do criador (B-17).
3. **Executar a Fase 0 (6 semanas)** com orçamento aprovado (B-13): entrevistas e pilotos com empresas e criadores (B-06, B-14), validação de disposição a pagar (B-16) e pesquisa de demanda (B-07).
4. **Executar os *spikes*** S-01…S-12, em especial login único, *split*, suporte e verificação de idade (B-08), e **escolher os fornecedores** (B-09).
5. **Portão G0:** empresas e criadores pagam? Só se sim, contratar os 6 engenheiros e abrir a Fase 1 (Doc 19), com portões G0–G4 ligando investimento a evidência (Docs 17 e 18). **Sem esse dado, as datas do roadmap não são compromisso.**

## 9. Como ler a documentação

| Perfil | Comece por |
|---|---|
| Patrocinador / diretoria | Este resumo → Doc 17 (§1, §6) → Doc 19 (§1) → Doc 16 (§1) |
| Produto | Docs 03, 04, 05, 07 → Doc 14 |
| Tecnologia | Docs 11, 12, 13 → `sql/` e `api/` → Doc 06 |
| IA | Doc 08 → Doc 16 (§7) → Doc 20 (§5, testes de IA) |
| Marketing e vendas | Docs 09, 18 → Doc 17 (§2) |
| Operações / financeiro | Doc 10 → Doc 16 (§8, fiscal) → Doc 17 |
| Jurídico / DPO | Doc 16 → Doc 07 (§4.2–4.4) → Doc 13 (eventos e dados) |
| Design | Docs 15, 14 → `brand/` |
| QA | Doc 20 → Doc 05 (§14, Gherkin) |
