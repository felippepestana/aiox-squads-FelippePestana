# 04 — PRD: Documento de Requisitos de Produto

> **ApeX Plataforma de Cursos Livres** · Documento 04 · v1.2 · 30/12/2026 (v1.0: 21/10/2026) · Status: **Rascunho para validação** — revisado pelas decisões de 28–30/12/2026 (§10)
> Complementos: requisitos detalhados no [Doc 05](05-requisitos-funcionais.md) e [Doc 06](06-requisitos-nao-funcionais.md).

## 1. Contexto e problema

Criadores de conteúdo e instituições de cursos livres no Brasil hoje montam sua operação **costurando** 5 a 8 ferramentas (marketplace de pagamento, área de membros, e-mail, CRM, ferramenta de lives, helpdesk, emissor de nota), o que gera:

- dados fragmentados do aluno/comprador (sem visão única);
- trabalho manual recorrente (liberação de acesso, nota fiscal, reembolso, repasse, suporte);
- IA usada como "chatbot" isolado, não como equipe;
- risco jurídico (reembolso, LGPD, menores, alegações de certificado) gerido de forma artesanal.

**Problema a resolver:** *entregar uma plataforma única que ensine, venda e opere um negócio de cursos livres com o mínimo de intervenção humana, em conformidade com a legislação brasileira.*

**Quem paga (decisões Q-01 e Q-03, 28–30/12/2026):** a plataforma é licenciada como **software com a marca do cliente (white-label) desde a Fase 1**. Os **primeiros clientes são empresas e criadores de conteúdo, juntos**; **escolas ficam de fora por ora**. Os alunos são usuários dos ambientes (*tenants*) dos clientes. Se empresas e criadores **pagam** é a hipótese central da Fase 0 (H-07, H-08).

## 2. Objetivos e métricas

> Todas as metas são **propostas** e serão calibradas após 90 dias de dados reais.

### 2.1 North Stars

| North Star | Definição | Meta proposta (12 meses pós-lançamento) |
|---|---|---|
| **WAL-P** — Alunos Ativos Semanais com Progresso | Nº de alunos que concluíram ≥ 1 aula/atividade na semana | Crescimento sustentado; baseline na Fase 1 |
| **RA%** — Receita Automatizada | % da receita proveniente de pedidos sem toque humano (compra→pagamento→acesso→NF) | ≥ 90% |

### 2.2 Árvore de métricas

| Área | Métrica | Meta proposta |
|---|---|---|
| Aquisição | CPL, CAC, ROAS por canal | LTV/CAC ≥ 3 |
| Ativação | % que inicia a 1ª aula em ≤ 24 h após a compra | ≥ 70% |
| Engajamento | Taxa de conclusão de cursos pagos | ≥ 40% (cursos curtos) |
| Satisfação | NPS · CSAT do tutor IA | NPS ≥ 60 · CSAT ≥ 4,3/5 |
| Retenção | Churn mensal do ApeX Pass (voluntário / involuntário) | ≤ 6% total |
| Comercial | Taxa de reembolso (7 dias) · *chargeback* | ≤ 5% · ≤ 0,5% |
| Operação | Tickets resolvidos sem humano · 1ª resposta | ≥ 60% (F3: ≥ 70%) · ≤ 1 min (IA) / ≤ 2 h (humano) |
| Fiscal | NFS-e emitida automaticamente | 100% dos pedidos elegíveis |
| Conteúdo | Tempo do roteiro ao curso publicado (com Studio) | ≤ 3 dias para curso curto |
| IA | Taxa de erro factual no conjunto de teste (*golden set*) | ≤ 2% |
| IA | Custo de IA por aluno ativo/mês | Orçamento definido na Fase 1 |
| Plataforma | Disponibilidade · p95 de API | 99,9% · ≤ 400 ms |

## 3. Escopo

### 3.1 Dentro do escopo (visão completa, em fases)

13 módulos (ver [Doc 03](03-visao-produto-estrategia.md) §6): IAM, CAT, LMS, MED, LIV, ENG, PAY, MKT, CRM, AIX, OPS, DAT, PLT.

**Desde as decisões de 28–30/12/2026**, o escopo da Fase 1 inclui: *white-label* por *tenant* (domínio, marca, e-mails), licença de software cobrada do *tenant* e console da plataforma (EP-18); *split* de pagamento para criadores; venda a **menores com conta de responsável** (EP-17); *link* público e incorporação de curso; base i18n (textos, preços e moeda fora do código). **Exportação SCORM** e ***feeds* de catálogo** entram na Fase 2; **audiobook** e **jogos por IA** ficam para a Fase 4 (*Could*).

**Formatos de produto:** curso gravado, curso em turma, trilha, e-book, webinar (ao vivo e *evergreen*), workshop ao vivo, mentoria, assinatura (ApeX Pass), desafio, comunidade, evento, certificação/exame, kit/bundle, cartão-presente, licença corporativa (detalhes no [Doc 07](07-catalogo-formatos-produto.md)).

### 3.2 Fora do escopo (por ora)

| Item | Motivo |
|---|---|
| Cursos regulados (graduação, pós, técnico, EJA) | Exigem credenciamento e conformidade MEC; fora do posicionamento |
| Produtos físicos / logística | Sem necessidade para cursos livres |
| App nativo iOS/Android na Fase 1 | PWA cobre; app nativo avaliado na Fase 3 |
| Operação internacional (multi-moeda/idioma) | Fase 1 só em pt-BR e BRL, com textos, preços e moeda separados do código (RF-PLT-015, ADR-019); execução em outros idiomas e moedas na Fase 4 (Q-08) |
| Escolas e redes de ensino como clientes | Fora por ora (Q-03); reavaliar após o portão G1 |
| Videoconferência genérica | Apenas sessões educacionais |

## 4. Épicos e priorização (MoSCoW)

| Épico | Nome | Módulos | MoSCoW | Fase |
|---|---|---|---|---|
| EP-01 | Conta, acesso e consentimento | IAM | Must | 1 |
| EP-02 | Catálogo multiformato e páginas públicas/SEO | CAT | Must | 1 |
| EP-03 | Núcleo de aprendizagem (cursos, progresso, avaliações, certificado) | LMS, MED | Must | 1 |
| EP-04 | Checkout, pagamentos, *split* para criadores e acesso automático | PAY | Must | 1 |
| EP-05 | Operação mínima automatizada (NFS-e, reembolso, e-mails, painel admin) | OPS | Must | 1 |
| EP-06 | Tutor IA v1 + gateway de IA | AIX | Must | 1 |
| EP-07 | Webinars e workshops ao vivo | LIV | Should | 2 |
| EP-08 | Marketing: LPs, funis, e-mail, recuperação, afiliados | MKT, PAY | Should | 2 |
| EP-09 | Assinatura (ApeX Pass) e Pix Automático | PAY | Should | 2 |
| EP-10 | Comunidade e gamificação | ENG | Should | 2 |
| EP-11 | CRM e caixa de entrada omnichannel (WhatsApp) | CRM | Should | 2 |
| EP-12 | ApeX Studio (criação com IA) e créditos de IA | AIX | Should | 2 |
| EP-13 | Workflow engine visual e agentes de operação/vendas/suporte | OPS, AIX, CRM | Should | 3 |
| EP-14 | B2B, mentorias, certificações e credenciais verificáveis | PAY, LMS | Could | 3 |
| EP-15 | Analytics conversacional e previsões | DAT, AIX | Could | 3 |
| EP-16 | Marketplace aberto de instrutores e API pública | PLT, PAY | Could | 4 |
| EP-17 | Menores (conta de responsável) e ECA Digital | IAM, CAT, PAY, AIX, OPS, ENG | **Must** | 1 |
| EP-18 | White-label, *tenants* e licença de software | PLT, IAM, PAY, OPS | **Must** | 1 |

> **Mudanças de 28–30/12/2026:** o EP-17 **voltou a obrigatório** e passou para a Fase 1 (Q-02; antes: *Should*, Fase 2–3, condicionado a público 18+); o **white-label** saiu do EP-16 e virou o **EP-18**, na Fase 1 (Q-01). A conclusão do EP-17 depende do parecer B-03 e do RIPD (RF-OPS-040) **antes da primeira venda a menores**.

## 5. Escopo por fase (resumo)

```mermaid
gantt
    title Roadmap de alto nível (estimativa)
    dateFormat  YYYY-MM-DD
    axisFormat  %b/%y
    section Fase 0 — Fundação
    Validação (empresas e criadores pagam?), jurídico, spikes, design system :f0, 2026-11-02, 6w
    section Fase 1 — Vender e Entregar (MVP)
    Núcleo (white-label, catálogo, checkout com split, LMS, certificado, NFS-e, menores) :f1a, after f0, 32w
    Primeira venda                                    :milestone, m1, after f1a, 0d
    Complemento (tutor IA v1, busca, e-book, boleto)  :f1b, after f1a, 7w
    section Fase 2 — Crescer
    Ao vivo, funis, afiliados, assinatura, comunidade :f2, after f1b, 16w
    section Fase 3 — Automatizar
    Agentes, workflow visual, B2B, analytics         :f3, after f2, 16w
    section Fase 4 — Escalar
    Marketplace aberto, API pública, outros idiomas e moedas :f4, after f3, 24w
```

> As durações são **estimativas de planejamento** (detalhe e premissas no [Doc 19](19-roadmap-backlog-equipe.md)); a data de início é ilustrativa.
>
> **A Fase 1 foi reestimada de baixo para cima duas vezes.** A estimativa inicial de 17 semanas **não se sustentou** (v1.0: 619 pessoas-dia, ~32 semanas, ~25 até a primeira venda). **Com as decisões de 28–30/12/2026 (v1.2)** — white-label, menores com conta de responsável, *split*, suporte e i18n, **comprando** login único, checkout com *split* e suporte (**nenhum fornecedor escolhido**; a economia é hipótese) — o backlog soma **771 pessoas-dia (81 histórias)** e, com 6 engenheiros, leva **~40 semanas** (**~32 até a primeira venda**). Total do roadmap: **~101 semanas (~23 meses)**. **Q-09 está decidida** (Fase 0 de 6 semanas, depois núcleo com 6 engenheiros); **orçamento aprovado só para a Fase 0** (Q-05).

### Critérios de saída por fase

| Fase | Critérios de saída (resumo) |
|---|---|
| **0** | **G0: empresas e criadores pagam?** (H-07, H-08; critério definido em 01/01/2027: 2 empresas e 5 criadores, com pré-venda ou piloto pago) · marca ApeX consultada no INPI como marca única · fornecedores a comprar escolhidos (login único, pagamento com *split*, suporte) · parecer ECA Digital (B-03) e minutas de contrato (B-17) em curso · design system v0 · arquitetura e ADRs aprovados · análise do site de referência (Doc 02: parcial — falta o endereço da vitrine real) · política de reembolso e termos revisados por advogado |
| **1** | Fluxo ponta a ponta (cadastro → compra → acesso → aula → avaliação → certificado → NFS-e) em produção com ≥ 1 *tenant* de empresa e ≥ 1 de criador, cada um com domínio e marca próprios · *split* e repasse do criador funcionando · **venda a menores só após parecer B-03 e RIPD** · tutor IA com *golden set* ≥ meta · testes de segurança concluídos · LGPD operacional (DSAR, consentimentos) |
| **2** | Primeiro webinar/workshop ao vivo com ≥ 200 participantes sem incidentes · funil evergreen rodando · assinatura com Pix Automático/cartão · afiliados com pagamento automático |
| **3** | ≥ 60% dos tickets resolvidos por IA · ≥ 5 fluxos operacionais no workflow engine · piloto B2B concluído |
| **4** | Primeiro criador externo vende no marketplace aberto sem intervenção da equipe · API pública documentada · outros idiomas e moedas, se houver demanda (Q-08) |

## 6. Requisitos de alto nível por épico

| Épico | Resultado esperado | Requisitos-chave (ver Doc 05) |
|---|---|---|
| EP-01 | Cadastro/login seguro e consentido | RF-IAM-001…022 |
| EP-02 | Qualquer formato aparece em vitrine indexável, com *link* público e incorporação (*embed*) | RF-CAT-001…027 |
| EP-03 | Aluno conclui curso e obtém certificado verificável | RF-LMS-001…040, RF-MED-001…020 |
| EP-04 | Compra com Pix/cartão/boleto libera acesso em segundos; a venda do criador é dividida e repassada | RF-PAY-001…030, RF-PAY-040…046 |
| EP-05 | Admin opera sem planilhas | RF-OPS-001, 002, 009…010, 022, 029…032, 035 (e demais do módulo OPS na Fase 2) |
| EP-06 | Aluno tira dúvidas com citações das aulas | RF-AIX-001…011, 015…016, 018, 024 |
| EP-07 | Evento ao vivo com inscrição, lembretes, replay e presença | RF-LIV-001…030 |
| EP-08 | Campanha ponta a ponta criada e medida na plataforma | RF-MKT-001…025, RF-PAY-019…021 |
| EP-09 | Cobrança recorrente com recuperação | RF-PAY-031…039 |
| EP-10 | Engajamento e retenção | RF-ENG-001…020 |
| EP-11 | Lead tratado do primeiro contato ao fechamento | RF-CRM-001…019 |
| EP-12 | Instrutor cria conteúdo com IA e revisão | RF-AIX-013, 017, 020…023, 025 |
| EP-13 | Fluxos operacionais configuráveis e agentes governados | RF-OPS-001…008, RF-AIX-028…038 |
| EP-14 | B2B, mentorias, certificações e credenciais | RF-PAY-039, RF-LIV-026, RF-LMS-018, RF-CRM-013 |
| EP-15 | Analytics conversacional e previsões | RF-DAT-001…012, RF-AIX-034…035 |
| EP-16 | Marketplace aberto e API pública | RF-PLT-002, 005, 018 |
| EP-17 | Menores e ECA Digital: verificação de idade, conta de responsável, consentimento parental, compra autorizada, IA e dados com salvaguardas | RF-IAM-014, 015, 023, RF-CAT-027, RF-PAY-047, RF-AIX-042, RF-OPS-040, RF-ENG-006 |
| EP-18 | Cada cliente tem o seu ambiente com a sua marca e paga a licença | RF-PLT-009, 010, 019…021, RF-IAM-022, RF-OPS-025 |

> Um requisito pode servir a mais de um épico. A fonte da verdade é o [Doc 05](05-requisitos-funcionais.md).

## 7. Premissas, dependências e restrições

**Premissas**
- A1: Plataforma **white-label licenciada** desde a Fase 1; primeiros clientes: **empresas e criadores** (ADR-001, Q-01, Q-03). Escolas ficam de fora por ora.
- A2: **Menores permitidos na Fase 1 com conta de responsável** e verificação de idade além da autodeclaração (ADR-010 revisado, Q-02), sujeito ao parecer B-03.
- A3: Contratação de PSP **com divisão de pagamento**, **login único**, **suporte (*helpdesk*)**, provedor de vídeo, provedor de ao vivo, ESP e emissor fiscal como serviços (ADR-003, ADR-004, ADR-006; Q-09). **Nenhum fornecedor foi escolhido.**
- A4: Fase 0 de 6 semanas para validar se empresas e criadores pagam; depois, núcleo com **6 engenheiros** (Doc 19). **Orçamento aprovado só para a Fase 0** (Q-05).
- A5: Fase 1 em **pt-BR e BRL**, com textos, preços e moeda separados do código (ADR-019, Q-08).

**Dependências externas**
- D1: Aprovação do PSP e dos meios (Pix, Pix Automático, cartão, boleto).
- D2: Verificação de domínio e *templates* aprovados no canal WhatsApp Business.
- D3: Emissor de NFS-e padrão nacional (obrigatório para optantes do Simples a partir de 01/11/2026, conforme fontes consultadas — confirmar com contador).
- D4: Registro/consulta de marca no INPI.

**Restrições**
- R1: LGPD, CDC, Marco Civil, ECA Digital, LBI (ver Doc 16).
- R2: Política de rede e *data residency* conforme contratos de IA/nuvem.
- R3: Custo unitário de IA e vídeo limitado por orçamento por agente/aluno.

## 8. Riscos principais (visão PRD)

| ID | Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|---|
| R-01 | Alucinação do tutor IA gerando orientação errada | Média | Alto | RAG com citação obrigatória, *golden set*, escalonamento, avisos |
| R-02 | Alegação indevida de validade do certificado | Média | Alto | Guardião de Compliance bloqueia termos proibidos; revisão jurídica |
| R-03 | Fraude/chargeback em cartão | Média | Médio | Antifraude do PSP, regras, 3DS, monitoramento |
| R-04 | Pirataria de vídeo | Alta | Médio | URL assinada + DRM + marca d'água + detecção de compartilhamento |
| R-05 | Dependência de fornecedor (PSP/IA/vídeo) | Média | Alto | Adapters, multi-provedor, contratos com saída |
| R-06 | Custo de IA fora de controle | Média | Alto | Orçamento por agente, cache, roteamento de modelos, créditos |
| R-07 | Restrições de plataforma (WhatsApp/Meta) em IA | Média | Médio | Escopo de atendimento (não "chatbot geral"), opt-in, monitorar política |
| R-08 | Dados de menores e venda a menores por criadores (ECA Digital, LGPD) | **Média** | Muito alto | Conta de responsável e verificação de idade além da autodeclaração (Fase 1); faixa etária por produto; RIPD antes da primeira venda; contrato do criador com responsabilidades e divisão de obrigações; **parecer B-03**; sem perfilamento nem IA autônoma com menores |
| R-09 | Mudanças regulatórias (IA, ECA Digital, reforma tributária) | Alta | Médio | Monitor regulatório (agente + jurídico), arquitetura configurável |
| R-10 | Colisão da marca "ApeX" (marca única, Q-06) | Média | Alto | Busca de anterioridade INPI como **marca única** (classes 9, 35, 41, 42) antes de investir |
| R-11 | Escopo excessivo: o backlog da Fase 1 excede a capacidade de 6 engenheiros no prazo desejado (números em §5 e no Doc 19) | **Alta (confirmada)** | Alto | Núcleo × complemento; *buy-over-build* (login único, checkout com *split*, suporte; Q-09); portões de decisão (Doc 17 §6) |
| R-12 | Aderência ao site de referência verificada **só em parte**: o domínio serve um SaaS white-label; a vitrine do *tenant* não foi observada (endereço ainda a informar) | Média | Médio | Obter a URL/material da vitrine e concluir o Doc 02 na Fase 0 (B-01) |
| R-13 | **Empresas e criadores podem não pagar** pela licença ou comissão no valor necessário (hipótese central, sem dado) | **Média-alta** | Muito alto | Fase 0 de 6 semanas com pré-venda/piloto pago e portão G0; orçamento só para a Fase 0 (Q-05); nenhuma contratação da equipe-núcleo antes do G0 |
| R-14 | **Responsabilização da plataforma** por conteúdo e vendas do criador (CDC, ECA Digital, LGPD, direitos autorais) | Média | Alto | Contrato com divisão de responsabilidades; KYC/KYB; Guardião de Compliance; faixa etária por produto; parecer jurídico (B-03, B-17) |
| R-15 | **Dependência de fornecedores comprados** (login único, checkout com *split*, suporte), nenhum escolhido | Média | Alto | Adapters (ADR-006, ADR-004); critérios e contrato com saída (B-09); *spikes* S-01 e S-07 |

## 9. Critérios de lançamento (Go/No-Go da Fase 1)

- [ ] Fluxo ponta a ponta validado em produção com compras reais de baixo valor.
- [ ] Reembolso de 7 dias automatizado e testado.
- [ ] NFS-e emitida automaticamente (ou rotina contábil validada por contador).
- [ ] DSAR (acesso/exclusão) executável em ≤ 15 dias com roteiro e logs.
- [ ] Teste de invasão (pentest) sem achados críticos/altos abertos.
- [ ] Monitoramento, alertas e *runbooks* ativos; *backup* restaurado em teste.
- [ ] Termos de Uso, Privacidade, Reembolso e Cookies publicados e revisados por advogado.
- [ ] Acessibilidade: auditoria WCAG 2.2 AA nas jornadas críticas sem bloqueadores.
- [ ] Tutor IA: *golden set* e testes de segurança (injeção de prompt) aprovados.
- [ ] Isolamento entre *tenants* e *white-label* (domínio, marca, e-mails) testados com ≥ 1 empresa e ≥ 1 criador.
- [ ] *Split* e repasse do criador testados ponta a ponta (venda, retenção, reembolso, repasse).
- [ ] Menores: verificação de idade, conta de responsável, consentimento parental e compra autorizada testados; parecer B-03 e RIPD concluídos **antes da primeira venda a menores**.

## 10. Decisões e questões abertas

> **Fonte:** decisões do patrocinador tomadas entre **28 e 30/12/2026** e comunicadas ao projeto em 30/12/2026, em resposta às perguntas abertas de 15/12/2026. **A ata (B-15) está em rascunho em `atas/ata-01-decisoes-28-30-12-2026.md`; falta revisar e assinar.** Estados: ✅ decidida · ⏳ aberta.

| ID | Pergunta | Estado | Decisão ou pendência | Reflexo na especificação |
|---|---|---|---|---|
| Q-01 | A ApeX será operação própria, marketplace ou white-label? | ✅ | **White-label já na Fase 1** (ADR-001 decidido). O marketplace aberto segue na Fase 4. | ADR-001; EP-18; RF-PLT-009, 010, 019…021, RF-IAM-022; Doc 03 §3 |
| Q-02 | Público inicial: 18+ ou inclui menores? | ✅ (parecer ⏳) | **Criadores podem vender a menores na Fase 1.** Entram **conta de responsável** e **verificação de idade além da autodeclaração** (ECA Digital). O **contrato com o criador** define a responsabilidade dele por conteúdo e por venda a menores e a divisão das obrigações de ECA Digital e LGPD. EP-17 volta a obrigatório; ADR-010 vira "menores com conta de responsável". **O parecer B-03 continua** (método de verificação, idade mínima, escopo da lei). | ADR-010; EP-17; RF-IAM-014, 015, 023, RF-CAT-027, RF-PAY-047, RF-AIX-042, RF-OPS-025, 040; Doc 16 §5 |
| Q-03 | Quem são os primeiros clientes? *(a pergunta original — "quais áreas/cursos iniciais?" — foi reformulada pela decisão)* | ✅ | **Empresas e criadores de conteúdo, os dois juntos, na Fase 1.** **Escolas ficam de fora por ora.** As áreas de conteúdo passam a ser escolha de cada cliente; a pesquisa de demanda (B-07) olha a demanda **dos clientes**. | Docs 03, 18; P4, P10 |
| Q-04 | Regime tributário e CNAE da operadora | ⏳ | **Aberta:** depende de parecer de contador. A receita passa a ser **licença de software** e, para criadores, talvez **comissão** — o enquadramento muda conforme o caso. | B-10; Doc 16 §8; Doc 17 |
| Q-05 | Orçamento e equipe disponíveis | ✅ | **Orçamento só para a Fase 0, por ora.** As fases seguintes **não têm orçamento aprovado** até o portão G0. | Docs 17, 19 |
| Q-06 | A ApeX se ligará à marca/ecossistema "ApeX"? | ✅ | **Mesma marca ApeX.** O Doc 15 volta ao **fundo carbono** e à **fonte de títulos** da ApeX; grafia do nome unificada ("ApeX"); **busca no INPI como marca única**. | Doc 15; `brand/`; ADR-012; B-02 |
| Q-07 | Candidatos a RF do Doc 02 §5 e conclusão da análise do site de referência | ✅ (site ⏳) | **Entram:** link público e incorporação de curso, *feeds* de catálogo e exportação SCORM. **Audiobook e jogos por IA:** Fase 3 ou 4. **Fases confirmadas em 01/01/2027:** link público e incorporação na Fase 1 (*Should*); *feeds* e SCORM na Fase 2 (*Should*); audiobook e jogos por IA na Fase 4 (*Could*). **Pendente:** o **endereço da vitrine real** do Juntos na Escola. | RF-CAT-026, RF-MKT-026, RF-LMS-041, RF-MED-021, RF-AIX-043; Doc 02 §5; B-01 |
| Q-08 | Idiomas/moedas fora do pt-BR/BRL são requisito de curto prazo? | ✅ | **Português e real na Fase 1**, com textos, preços e moeda **separados no código** para traduzir depois. | ADR-019; RF-PLT-015, RF-CAT-025 |
| Q-09 | Como equilibrar prazo, equipe e escopo da Fase 1? | ✅ | **Fase 0 de 6 semanas** para validar se empresas e criadores pagam; depois **núcleo com 6 engenheiros, comprando login único, checkout com divisão de pagamento e suporte**. **Nenhum fornecedor foi escolhido.** Docs 17 e 19 reestimados para esse escopo. | ADR-003, 004, 006; Docs 17, 19; B-09 |
| Q-10 | Qual o modelo e o preço da cobrança: licença de software (empresas) × comissão (criadores)? *(nova, derivada de Q-01/Q-04)* | ⏳ | **Aberta:** validar na Fase 0 (H-07, H-08); depende do parecer fiscal (Q-04). | Docs 03 §3.2, 17 |

> **Confirmado pelo patrocinador em 31/12/2026:** "suporte" em Q-09 é **ferramenta de atendimento (*helpdesk*)**, não atendimento humano terceirizado. Se isso mudar, o custo operacional muda (Doc 17).

### 10.1 O que pode ficar em aberto e o que fechar antes do G0

> **Sugestão desta especificação (31/12/2026), não decisão do patrocinador.** Os pareceres jurídicos e fiscais precisam vir de profissionais; os prazos de cada um dependem de quem for contratado e devem ser pedidos na contratação.

| Pendência | Pode ficar em aberto? | Fechar até | Por quê |
|---|---|---|---|
| Endereço da vitrine do Juntos na Escola (B-01) | **Sim** | Sem prazo | Não bloqueia nenhuma decisão de produto; só completa o Doc 02. Sem o endereço, o Doc 02 permanece "vitrine não observada" (R-12). |
| Q-10 — licença × comissão e preço | **Sim, até o G0** | G0 | É o que a Fase 0 testa. Oferecer as duas formas nos pilotos (B-16) e decidir com os números (H-07, H-08). |
| Q-04 — parecer do contador (B-10) | **Sim, mas contratar já** | Antes da primeira cobrança real; ideal antes de calibrar o preço no G0 | O contador demora; a pergunta é uma só: enquadramento de licença de software (empresas) e de comissão ou divisão de pagamento (criadores). |
| Parecer ECA Digital (B-03) e contratos (B-17) | **Sim para construir; não para vender a menores** | Antes da **primeira venda a menores** (com o RIPD) | O parecer não bloqueia o desenvolvimento. Os primeiros produtos podem sair como 18+ e a venda a menores ser liberada por produto (faixa etária por produto) quando o parecer sair; isso preserva a decisão Q-02. Contratar o mesmo escritório para B-03 e B-17. |
| Fonte vetorial oficial do logotipo | **Sim** | Antes do lançamento | Os SVGs de `brand/assets/` reproduzem a geometria do PDF do brandbook e servem à Fase 0. |
| Paleta de gráficos do tema claro | **Sim** | Quando houver painel no tema claro | Só o tema escuro foi definido (Doc 15 §4.5). |
| Migration SQL (domínios por *tenant*, planos, licenças) | **Sim** | Início da Fase 1, depois do G0 | Escrever antes do G0 é trabalho em risco se os pilotos não pagarem (Doc 12 §9). |
| **Ata das decisões (B-15)** | **Não** | Semana 1 | **Rascunho pronto** em `atas/ata-01-decisoes-28-30-12-2026.md`; falta revisar e assinar. Já inclui as propostas confirmadas em 01/01/2027 (fase de cada item de Q-07, equipe de 4 pessoas da Fase 0 e valor de referência da Fase 0, que segue ilustrativo). O critério do G0 já está preenchido; os responsáveis e os prazos estão em branco, e a comissão de referência dos criadores foi deixada em aberto por decisão do patrocinador (fecha com a Q-10). |
| **Critério numérico do G0 (N empresas e M criadores)** | **Não** | **Antes de iniciar B-14 e B-16** | **Definido em 01/01/2027:** 2 empresas e 5 criadores, com pré-venda ou piloto pago, e licença de referência de R$ 1.500 por mês. **A comissão de referência dos criadores foi deixada em aberto por decisão do patrocinador em 01/01/2027; fecha com a Q-10, até o G0.** Sem critério, "empresas e criadores pagam?" vira opinião, e o G0 decide a contratação dos 6 engenheiros (Doc 17 §6.2). |
| **Busca no INPI como marca única (B-02)** | **Não** | Semana 1, antes de investir em domínios e marca | Barata e rápida; o risco R-10 afeta os dois produtos. |
| **Validação dos diagramas Mermaid** | **Não, para aprovar o PR** | Antes de tirar o PR do rascunho | Rodar `node scripts/validate-mermaid.mjs` em ambiente com acesso ao npm (README §5). |
