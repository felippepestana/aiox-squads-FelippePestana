# ApeX — Plataforma de Cursos Livres

> Pacote de documentação para projetar e desenvolver uma plataforma EAD brasileira que **ensina, vende e opera quase sozinha**, com IA, automação operacional e vendas automáticas.
> Versão 1.2.1 · 01/01/2027 (v1.2: 30/12/2026; v1.1: 15/12/2026; v1.0: 21/10/2026) · Status: **rascunho; decisões do patrocinador de 28–30/12/2026 incorporadas; ata (B-15) em rascunho, falta assinar**
> Comece pelo [**Resumo Executivo**](00-resumo-executivo.md).

> 🟡 **O site de referência `juntosnaescola.com.br` foi analisado só em parte** (15/12/2026, somente leitura): o domínio serve o app de um fornecedor de SaaS white-label, **não** a vitrine do *tenant* "Juntos na Escola", que **não foi observada**. O que se leu são alegações de marketing, **não verificadas**. Detalhes, limites e candidatos a requisito em [`02-juntos-na-escola-levantamento.md`](02-juntos-na-escola-levantamento.md).

---

## 1. Documentos

| # | Documento | Para quê |
|---|---|---|
| 00 | [Resumo executivo](00-resumo-executivo.md) | Visão geral, achados, o que foi verificado, decisões pendentes |
| 01 | [Pesquisa e benchmark](01-pesquisa-benchmark.md) | Plataformas analisadas, mapa de capacidades C-01…C-19, lacunas de mercado |
| 02 | [Levantamento do site de referência](02-juntos-na-escola-levantamento.md) | **Parcial (v1.2)** — app do fornecedor lido; falta o endereço da vitrine do *tenant*; matriz declarado × ApeX; candidatos a RF decididos |
| 03 | [Visão de produto e estratégia](03-visao-produto-estrategia.md) | Visão, pilares, personas, módulos, hipóteses |
| 04 | [PRD](04-prd.md) | Objetivos, KPIs, épicos, fases, riscos, questões abertas |
| 05 | [Requisitos funcionais](05-requisitos-funcionais.md) | 370 requisitos por módulo, com critérios de aceite (Gherkin) |
| 06 | [Requisitos não funcionais](06-requisitos-nao-funcionais.md) | Desempenho, segurança, privacidade, acessibilidade, IA, custo |
| 07 | [Catálogo de formatos](07-catalogo-formatos-produto.md) | 16 formatos de produto, estados, certificação, reembolso |
| 08 | [IA: arquitetura e agentes](08-ia-arquitetura-e-agentes.md) | Gateway, RAG, 15 agentes, autonomia, segurança, avaliações |
| 09 | [Marketing, vendas e captação](09-marketing-vendas-captacao.md) | Funis, recuperação, SEO/GEO, afiliados, integridade comercial |
| 10 | [Gestão operacional](10-gestao-operacional-administracao.md) | Modelo operacional, workflows, torre de controle, runbooks |
| 11 | [Arquitetura técnica](11-arquitetura-tecnica.md) | Visão C4, stack, multi-tenancy, segurança, *spikes*, 19 ADRs |
| 12 | [Modelo de dados](12-modelo-de-dados.md) | Esquemas, regras impostas no banco, retenção |
| 13 | [API e eventos](13-api-e-eventos.md) | Convenções, recursos, catálogo de eventos, webhooks |
| 14 | [UX, jornadas e telas](14-ux-jornadas-telas.md) | Arquitetura de informação, jornadas, mapa de telas, *wireframes* |
| 15 | [Identidade visual](15-identidade-visual-apex.md) | Marca única ApeX: símbolo, cores, tipografia, interface, voz, uso da marca |
| 16 | [Jurídico e compliance](16-juridico-compliance.md) | Obrigações legais, riscos, documentos a produzir, fontes |
| 17 | [Negócio e financeiro](17-negocio-financeiro.md) | Modelo de receita, custos, cenários, "o que precisa ser verdade", portões |
| 18 | [*Go-to-market*](18-go-to-market.md) | Lançamento em etapas, canais, programa de instrutores e afiliados |
| 19 | [Roadmap, backlog e equipe](19-roadmap-backlog-equipe.md) | Fases, backlog da Fase 1, equipe, riscos de execução |
| 20 | [QA, testes e aceite](20-qa-testes-aceite.md) | Estratégia de testes, matriz crítica, IA, Go/No-Go |
| 21 | [Glossário](21-glossario.md) | Termos de negócio, produto, IA, engenharia e legislação |

## 2. Ativos que acompanham os documentos

```text
docs/apex-cursos-livres/
├── 00…21-*.md                  # documentação (pt-BR)
├── sql/
│   ├── 001_schema.sql          # 13 schemas, 124 tabelas, RLS, ledger, auditoria
│   ├── 002_ai_vector.sql       # RAG com pgvector e ACL por entitlement
│   └── verify_001.sql          # 33 verificações comportamentais (transação revertida)
├── api/openapi.yaml            # contrato OpenAPI 3.1
├── brand/
│   ├── assets/*.svg            # símbolo ApeX, ícone, favicon (sólido, contorno, mono)
│   ├── tokens.css|json         # design tokens gerados (scripts/gen_tokens.py)
│   └── brandboard.html         # prancha da marca (abre direto no navegador)
├── modelo-financeiro/          # simulador de 24 meses e CSVs por cenário
├── backlog/backlog-fase1.csv   # 81 histórias rastreadas a requisitos
├── atas/                       # rascunho da ata das decisões do patrocinador (B-15)
└── scripts/                    # verificação e geração (ver §3)
```

A marca é a **mesma da ApeX já existente** ([`docs/brand`](../brand/README.md)). A prancha privada publicada antes (índigo) está **desatualizada**; use `brand/brandboard.html`.

## 3. Como regenerar e verificar

Execute a partir de `docs/apex-cursos-livres/`. Scripts em Python usam só a biblioteca padrão.

| Objetivo | Comando |
|---|---|
| Contar requisitos por módulo/prioridade/fase (tabela do Doc 05 §15) | `python3 scripts/count_rf.py 05-requisitos-funcionais.md` |
| Rodar o modelo financeiro e regravar `cenario_*.csv` | `python3 modelo-financeiro/model.py` |
| Validar backlog × requisitos e comparar esforço × capacidade | `python3 scripts/estimate_backlog.py --engineers 6 --weeks 17` |
| Regerar blocos gerados do Doc 17 (conclusões, linha do tempo, modelo) | `python3 scripts/render_doc17.py` |
| Regerar o bloco de backlog do Doc 19 | `python3 scripts/render_doc19.py` |
| Regerar *tokens* de design | `python3 scripts/gen_tokens.py` |
| Verificar links, IDs (RF/ADR/Q/B) e ponteiros "Doc N §M" | `python3 scripts/check_docs.py` |
| Validar e renderizar todos os diagramas Mermaid | `MERMAID_DIR=… CHROMIUM=… node scripts/validate-mermaid.mjs` (instalação no cabeçalho do script) |
| Validar o esquema SQL em um banco descartável | `DATABASE_URL=postgresql://… scripts/verify-schema.sh` ou `scripts/verify-schema.sh --ephemeral` (**não** executar como root) |
| Lint do contrato da API | `npx @redocly/cli lint api/openapi.yaml` |

> Os blocos entre `<!-- …:START -->` e `<!-- …:END -->` nos Docs 05, 17 e 19 são **gerados**; edite a fonte (tabelas, `model.py`, CSV) e rode o script, não o texto gerado.

## 4. Convenções

- **Idioma:** documentação em português do Brasil; código, comentários, commits e identificadores em inglês.
- **Identificadores:** `RF-<MÓDULO>-NNN` (requisito), `EP-nn` (épico), `ADR-nnn`, `S-nn` (*spike*), `Q-nn` (questão aberta), `B-nn` (ação da Fase 0), `R-nn`/`RJ-nn` (risco), `T-nnn` (teste), `WF-…` (workflow), `AG-nn` (agente), `F-nn` (formato). Ver o [glossário](21-glossario.md) §7.
- **Níveis de verificação jurídica (Doc 16):** ✅ fonte primária consultada · 🟡 fonte secundária ou fontes divergentes · ⬜ não verificado.
- **Todo valor financeiro é ilustrativo** até ser substituído por cotações e dados reais da Fase 0.

## 5. Status da verificação

| Item | Resultado | Observação |
|---|---|---|
| Esquema SQL em PostgreSQL 16 efêmero | ✅ 33/33 verificações | RLS, FKs compostas, ledger balanceado, tabelas *append-only*, publicação condicionada à aprovação do Guardião, busca vetorial com ACL e texto completo |
| OpenAPI 3.1 | ✅ válido no *linter* | Um aviso (resposta 4XX ausente em `GET /events`) foi corrigido |
| Contraste de cores (Doc 15) | ✅ 38 pares de texto calculados (19 por tema) + foco | Meta WCAG 2.2 AA, **exigida pelo gerador** (`gen_tokens.py` falha abaixo de 4,5:1); paleta de dados de 5 cores verificada para daltonismo **só no tema escuro** |
| Símbolo e tokens | ✅ símbolo renderizado em Chromium e conferido contra o PDF do brandbook | Geometria lida do PDF; **substituir pelos arquivos oficiais**. Fontes (Space Grotesk/Inter/JetBrains Mono) via Google Fonts **não** testadas em produção |
| Modelo financeiro | ✅ invariantes internos | Premissas **não validadas**; é um teste de estresse, não previsão |
| Backlog × requisitos | ✅ 114/114 *Must* e 15/15 *Should* da Fase 1 cobertos | Estimativas grosseiras (S/M/L); histórias novas e economias de compra **não** revisadas por engenharia |
| Diagramas Mermaid | 🟡 28/28 válidos na v1.1 (análise + renderização). **Na v1.2 a renderização não foi repetida** | Os Gantt dos Docs 04 e 19 foram alterados e passaram só por checagem estática (sem dois-pontos extras em nomes de tarefa, sem `after` solto); o rótulo "ApeX" mudou em outros. Rodar `scripts/validate-mermaid.mjs` (§3) antes de aprovar |
| Links, IDs e ponteiros entre documentos | ✅ sem pendências em `check_docs.py` | 370 RFs, 19 ADRs, 10 questões, 17 ações da Fase 0 |
| Textos legais, prazos e alíquotas | 🟡/⬜ | Pesquisa em fontes públicas, **sem parecer de advogado ou contador** |
| Anterioridade da marca no INPI (marca única) | ⬜ | Não realizada (B-02) |
| Preços de fornecedores, salários, CPL/conversão, economia das compras | ⬜ | Hipóteses; validar na Fase 0 (B-09, B-14, B-16) |
| Site `juntosnaescola.com.br` | 🟡 | Parcial: app do fornecedor lido (somente leitura); vitrine do *tenant* não observada (endereço ainda em aberto); nada testado (B-01) |

## 6. Pendências e decisões

1. **Revisar e assinar a ata** das decisões de 28–30/12/2026 (rascunho em [`atas/`](atas/ata-01-decisoes-28-30-12-2026.md); inclui as propostas confirmadas em 01/01/2027) e **fechar as abertas** (B-15): **Q-04** (parecer do contador), **Q-10** (modelo e preço da cobrança) e o **endereço da vitrine** do *Juntos na Escola* (B-01).
2. **Contratar** busca INPI como marca única (B-02), **parecer ECA Digital para venda a menores** (B-03; pré-condição da primeira venda a menores), parecer fiscal (B-10) e minutas de contrato (B-17) antes de investir em marca, checkout e emissão de notas.
3. **Executar a Fase 0 de 6 semanas** (orçamento só dela, Q-05) e passar pelo portão **G0 — empresas e criadores pagam?** antes de contratar os 6 engenheiros do núcleo (Q-09; Doc 19).
4. **Executar** os *spikes* S-01…S-12 e **escolher** os fornecedores de login único, *split* e suporte (nenhum escolhido; Doc 11 §13, B-09).

## 7. Relação com o restante do repositório

Esta pasta é independente dos squads. O Doc 08 propõe reaproveitar o squad [`squads/education`](../../squads/education) (frameworks pedagógicos e o checklist `mec-curso-livre-check.md`) como base de regras do ApeX Studio e do Guardião, **copiando e versionando as regras dentro do produto** (ADR-016) em vez de depender deste repositório em produção.

## 8. Histórico de revisões

| Versão | Data | Mudança |
|---|---|---|
| 1.0 | 21/10/2026 | Pacote inicial (Docs 00–21, `sql/`, `api/`, `brand/`, `modelo-financeiro/`, `backlog/`, `scripts/`). Site de referência **não acessado** |
| 1.1 | 15/12/2026 | Site de referência **analisado em parte** (somente leitura): Doc 02 reescrito (v1.1); Doc 01 §2.12; Docs 00, 04, 16, 19 e README ajustados. **Nenhum requisito alterado** (357 RFs); 5 candidatos a RF aguardam decisão do PM |
| 1.2 | 30/12/2026 | **Decisões do patrocinador de 28–30/12/2026** (Q-01…Q-03, Q-05…Q-09; Q-04 e Q-10 abertas): white-label na Fase 1 (ADR-001), clientes = empresas e criadores, menores com conta de responsável (ADR-010, EP-17), compra de login único/*split*/suporte (Q-09), i18n-ready (ADR-019), **marca única ApeX** (Docs 15, `brand/`, grafia unificada), Fase 0 de 6 semanas com orçamento só dela. **370 RFs** (203/129/38; 129 na Fase 1), 18 épicos (novo EP-18), **81 histórias / 771 pessoas-dia** (núcleo 629), 19 ADRs, 12 *spikes*, 10 questões, 17 ações da Fase 0; Docs 17 e 19 reestimados (primeira venda ~7 semanas mais tarde); Docs 00, 01–21 e README ajustados |
| 1.2.1 | 01/01/2027 | **Confirmações do patrocinador:** "suporte" = *helpdesk* e grafia "ApeX" (31/12/2026); fase de cada item de Q-07, equipe de 4 pessoas e valor de referência da Fase 0 (01/01/2027). **Classificação das pendências** (Doc 04 §10.1, Doc 19 §3.1), **critério do G0** (2 empresas e 5 criadores com pré-venda ou piloto pago; licença de referência R$ 1.500/mês; comissão deixada em aberto por decisão do patrocinador) e **rascunho da ata B-15** (`atas/`). Nenhum requisito, estimativa ou número do modelo alterado |
