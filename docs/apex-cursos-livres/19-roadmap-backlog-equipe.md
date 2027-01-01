# 19 — Roadmap, Backlog, Equipe e Riscos

> **ApeX Plataforma de Cursos Livres** · Documento 19 · v1.2 · 30/12/2026 (v1.0: 21/10/2026) · Status: **Rascunho reestimado pelas decisões de 28–30/12/2026 (Q-05, Q-09)**
> Backlog: [`backlog/backlog-fase1.csv`](backlog/backlog-fase1.csv) · Verificação: [`scripts/estimate_backlog.py`](scripts/estimate_backlog.py) · Requisitos: [Doc 05](05-requisitos-funcionais.md) · Financeiro: [Doc 17](17-negocio-financeiro.md)

> ⚠️ **As estimativas aqui são grosseiras** (camisetas S/M/L convertidas em pessoas-dia) e servem para **expor o risco de escopo versus prazo**, não para comprometer datas. Devem ser recalibradas com o time real após os *spikes* da Fase 0. **Toda redução de esforço por compra de componente (login único, checkout com *split*, suporte) é hipótese: nenhum fornecedor foi escolhido** (B-09). Os tamanhos das histórias novas são estimativas da equipe de especificação, **ainda não revistas por engenharia**.

## 1. Achado principal

**Decisão Q-09 (28–30/12/2026):** Fase 0 de **6 semanas** para validar se empresas e criadores pagam; depois, **núcleo com 6 engenheiros, comprando login único, checkout com divisão de pagamento e suporte**. **Nenhum fornecedor foi escolhido.** O backlog foi reestimado para esse escopo.

**Resultado da reestimativa (hipóteses):** o escopo novo (white-label, menores com conta de responsável, *split* para criadores, *helpdesk*, i18n) acrescenta **+182 pessoas-dia** e a compra de componentes economiza **−30** (hipótese): saldo **+152**. A Fase 1 passa de **619 para 771 pessoas-dia** (81 histórias) e o **núcleo da primeira venda de 492 para 629**. Com 6 engenheiros e 65% de foco, o núcleo leva **~32 semanas (antes ~25)** e a Fase 1 completa **~40 (antes ~32)**; o roadmap total vai de **~94 para ~101 semanas**. O backlog cobre **114/114 requisitos *Must* e 15/15 *Should* da Fase 1**.

**Leitura para o patrocinador:** comprar login, *split* e suporte **não compensa** o escopo novo; o prazo **aumentou ~7 semanas** no núcleo. Se o prazo da primeira venda for crítico, as alavancas são ampliar a equipe, simplificar o núcleo ou deixar a venda a menores para depois — esta última **contraria a decisão Q-02** e só entra se o patrocinador a reabrir (§5, opções B a D; **nenhuma é recomendação desta especificação**). O custo de cada mês a mais está no [Doc 17](17-negocio-financeiro.md).

## 2. Roadmap

```mermaid
gantt
    title Roadmap baseado no backlog (estimativa)
    dateFormat  YYYY-MM-DD
    axisFormat  %b/%y
    section Fase 0 — Fundação
    Descoberta, spikes, jurídico, design system, arquitetura :f0, 2026-11-02, 6w
    section Fase 1 — Vender e Entregar
    Núcleo (primeira venda e entrega)         :f1a, after f0, 32w
    Primeira venda                            :milestone, m1, after f1a, 0d
    Complemento da Fase 1                     :f1b, after f1a, 7w
    section Fase 2 — Crescer
    Ao vivo, funis, afiliados, Pass, comunidade :f2, after f1b, 16w
    section Fase 3 — Automatizar
    Agentes, workflow visual, B2B, analytics  :f3, after f2, 16w
    section Fase 4 — Escalar
    Marketplace aberto, API pública, outros idiomas e moedas :f4, after f3, 24w
```

| Fase | Duração | Equipe (pessoas) | Marco de saída | Portão (Doc 17 §6) |
|---|---:|---:|---|---|
| **0 — Validação e fundação** | 6 semanas | 4 (confirmada em 01/01/2027; §6) | **Empresas e criadores pagam?** (H-07, H-08) + spikes, marca consultada, pareceres e minutas | **G0** |
| **1 — Vender e Entregar** | ~40 semanas (núcleo ~32) | 8 (6 engenheiros) | Fluxo ponta a ponta em produção com *tenants* white-label e *split*; **primeira venda** ao fim do núcleo | **G1** |
| **2 — Crescer** | 16 semanas | 10 | Evento ao vivo com ≥ 200 pessoas; funil evergreen; Pass | **G2** |
| **3 — Automatizar** | 16 semanas | 12 | ≥ 60% dos tickets por IA; workflow visual; piloto B2B | **G3** |
| **4 — Escalar** | 24 semanas | 14 | Instrutor externo vende sem a equipe; API pública | **G4** |

**Total: ~101 semanas (~23 meses)** (6 + 32 + 7 + 16 + 16 + 24), com a data de início ilustrativa (02/11/2026). **Orçamento aprovado só para a Fase 0** (Q-05): as demais fases dependem do portão G0.

## 3. Fase 0 — ações (backlog de descoberta)

| ID | Ação | Entregável | Responsável | Relação |
|---|---|---|---|---|
| B-01 | **Concluir a análise do site de referência**: o **endereço da vitrine real do Juntos na Escola ainda está em aberto**; informá-lo (o domínio analisado serve o app de um SaaS white-label). Os candidatos a RF **já foram decididos** (Q-07) | Doc 02 §10 completo | Produto | Q-07, R-12 |
| B-02 | **Busca de anterioridade no INPI como marca única "ApeX"** (classes 9, 35, 41, 42) e checagem de domínio/perfis | Relatório; registro ou plano alternativo | Jurídico | R-10, Q-06 |
| B-03 | **Parecer sobre ECA Digital para venda a menores por criadores**: método de verificação de idade **além da autodeclaração**, idade mínima, conta de responsável, consentimento parental, **papel e responsabilidade da plataforma × criador**. **Pré-condição da primeira venda a menores** | Parecer; ajuste do ADR-010 e do contrato do criador (B-17) | Jurídico/DPO | Q-02, R-08 |
| B-04 | **Benchmark por conta de teste** (checkout, recuperação, *order bump*, afiliados, certificado, app) de Hotmart, Kiwify e outras | Relatório comparativo | Produto | Doc 01 §5 |
| B-05 | Baixar e ler o **Censo EAD.BR** (ABED) e fontes de tamanho de mercado de infoprodutos | Resumo de mercado | Produto | Doc 01 §5 |
| B-06 | **Entrevistas** (8–10 por persona **P4 criador e P10 empresa**; P1 e P9 como complemento) | Personas validadas | UX | Doc 03 §4 |
| B-07 | **Pesquisa de demanda dos clientes** (que empresas e criadores precisam de uma plataforma white-label e em quais nichos) | Lista de nichos e de clientes-piloto | Produto/Growth | Q-03 |
| B-08 | **Executar os spikes S-01…S-12** (PSP **com *split***, NFS-e, workflow, vídeo, ao vivo, RAG, **login único**, RLS, e-mail/WhatsApp, antipirataria, **suporte**, **idade e responsável**) | Decisões ADR-003…008 | Tech lead | Doc 11 §13 |
| B-09 | **Escolher os fornecedores a comprar**: **login único, checkout com divisão de pagamento, suporte (*helpdesk*)**, ESP, emissor fiscal, vídeo e ao vivo, pelos critérios do Doc 11 §5.1. **Nenhum fornecedor está escolhido**; os esforços do backlog assumem a compra (hipótese) | Contratos e contas | Tech lead/Financeiro | Q-09, ADR-003/004/006 |
| B-10 | **Contador:** regime, CNAE, NFS-e, tratamento de e-book/curso/assinatura, retenções | Parecer fiscal | Financeiro | Q-04 |
| B-11 | **Nomear DPO**, ROPA inicial e plano de RIPD | Política e registros | DPO | RNF-PRV-02 |
| B-12 | **Design system v0** (tokens, componentes-base) | Biblioteca de UI | UX/Front | Doc 15 |
| B-13 | **Orçamento da Fase 0** (aprovado; Q-05) e **plano de contratação do núcleo de 6 engenheiros, condicionado ao G0** (Q-09) | Orçamento da Fase 0; plano de contratação condicional | Patrocinador | Doc 17 |
| B-14 | **Pilotos com clientes**: 1–2 empresas e 3–5 criadores no ambiente de demonstração white-label, com compra simulada ou real | Dados para o portão G0 | Produto/Growth | Doc 17 §6 |
| B-15 | **Registrar em ata** as decisões de 28–30/12/2026 (Q-01…Q-03, Q-05…Q-09) e **fechar as abertas**: Q-04 (parecer do contador), Q-10 (modelo de cobrança) e o endereço da vitrine (B-01) | Ata de decisões (**rascunho em `atas/ata-01-decisoes-28-30-12-2026.md`; falta revisar e assinar**) | Patrocinador | Doc 04 §10 |
| B-16 | **Validação de disposição a pagar**: oferta de licença e de comissão a empresas (P10) e criadores (P4); carta de intenção, pré-venda ou piloto pago; **critério numérico do G0 definido em 01/01/2027** (2 empresas e 5 criadores, com pré-venda ou piloto pago, e licença de referência de R$ 1.500 por mês; comissão de referência deixada em aberto por decisão do patrocinador; fecha com a Q-10) | Evidência para H-07/H-08 e o G0 | Produto/Patrocinador | H-07, H-08, Q-10, R-13 |
| B-17 | **Modelos de contrato**: contrato de licença white-label + DPA com o *tenant* (L-18) e **contrato do criador** (L-08) com responsabilidade por conteúdo, venda a menores e divisão de ECA Digital/LGPD; parecer sobre o enquadramento do *split* | Minutas revisadas por advogado | Jurídico/DPO | Q-02, RJ-13, RJ-14 |

### 3.1 Ordem sugerida da semana 1 e pendências que podem esperar

Sugestão desta especificação (31/12/2026), não decisão. A classificação completa, com o motivo de cada item, está no Doc 04 §10.1.

1. **Ata das decisões (B-15):** o rascunho está em `atas/ata-01-decisoes-28-30-12-2026.md` e já inclui as propostas confirmadas em 01/01/2027 (Q-07, equipe de 4 pessoas, valor de referência da Fase 0). Falta revisar e assinar.
2. **Critério numérico do G0**, definido **antes** de iniciar B-14 e B-16. **Definido em 01/01/2027:** 2 empresas e 5 criadores, com pré-venda ou piloto pago, e licença de referência de R$ 1.500 por mês. **A comissão de referência dos criadores foi deixada em aberto por decisão do patrocinador em 01/01/2027; fecha com a Q-10, até o G0.**
3. **Busca no INPI** (B-02), antes de investir em domínios e marca.
4. **Contador** (B-10): contratar já, com a pergunta única de Q-04; o parecer pode chegar depois, mas antes da primeira cobrança real.
5. **Advogado** (B-03 e B-17, o mesmo escritório): o parecer só bloqueia a **primeira venda a menores**, não o desenvolvimento.

**Podem ficar em aberto:** endereço da vitrine (B-01); Q-10 até o G0; fonte vetorial do logotipo; paleta de gráficos do tema claro; migration SQL de *tenants*, planos e licenças (início da Fase 1, depois do G0).

## 4. Backlog da Fase 1

Fonte única: [`backlog/backlog-fase1.csv`](backlog/backlog-fase1.csv). **Núcleo** = o que é indispensável para a **primeira venda e entrega** (cadastro → compra → acesso → aula → certificado → nota fiscal → reembolso → LGPD), agora **dentro de um *tenant* white-label, com *split* para o criador e, para menores, conta de responsável**. **Fora do núcleo** = complementos da Fase 1 (tutor IA e suas salvaguardas para menores, busca, e-book, link público, billing da plataforma etc.).

> Épicos do backlog: **EP-00** fundação de produto e qualidade (design system, *shell*, testes finais) · **EP-01** conta, acesso e consentimento · **EP-02** catálogo e páginas · **EP-03** aprendizagem e mídia · **EP-04** checkout e pagamentos · **EP-05** operação mínima e plataforma · **EP-06** tutor IA e gateway · **EP-17** menores e ECA Digital · **EP-18** white-label, *tenants* e licença (numeração alinhada ao [Doc 04](04-prd.md) §4).

> Pesos: **S = 4**, **M = 8**, **L = 15 pessoas-dia** (inclui desenvolvimento e testes; exclui produto e design). O tutor de IA (EP-06) é **diferencial**, mas **não é necessário para a primeira venda**.

<!-- BACKLOG:START -->
> Verificação automática (`scripts/estimate_backlog.py`): **81 histórias; 114/114 requisitos *Must* da Fase 1 cobertos; 15/15 *Should* da Fase 1 cobertos.**

#### Histórias

| ID | Épico | História | Requisitos | Tam. | Antes | Mudança | Núcleo |
|---|---|---|---|:-:|:-:|---|:-:|
| US-001 | EP-01 | Integração do login único comprado: cadastro, login por e-mail e senha, verificação de e-mail, recuperação e proteção contra força bruta, ligados ao perfil e ao tenant | IAM-001, IAM-004, IAM-018 | M | M | compra (hip.) | ✔ |
| US-002 | EP-01 | Login social com Google (fornecido pelo login único comprado) | IAM-002 | 0 | S | compra (hip.) |  |
| US-003 | EP-01 | Política de 2FA (TOTP e passkeys) obrigatória para equipe e criadores, sobre o login único comprado | IAM-005 | S | M | compra (hip.) | ✔ |
| US-004 | EP-01 | Perfil da pessoa com CPF validado e preferências de comunicação (descadastro em 1 clique) | IAM-007, IAM-009 | M | M | mantida | ✔ |
| US-005 | EP-01 | Consentimentos versionados com prova (versão, data/hora, IP) | IAM-008 | M | M | mantida | ✔ |
| US-006 | EP-01 | RBAC por tenant, papéis padrão e convite de equipe | IAM-010, IAM-013 | M | M | mantida | ✔ |
| US-007 | EP-01 | Gestão de sessões e dispositivos com limite de sessões (fornecida pelo login único comprado) | IAM-006 | 0 | S | compra (hip.) |  |
| US-008 | EP-01 | Verificação de idade além da autodeclaração e bloqueio de menor sem responsável (método a definir após o parecer B-03) | IAM-014 | M | S | ampliada | ✔ |
| US-009 | EP-01 | Auditoria de autenticação e autorização | IAM-017 | S | S | mantida | ✔ |
| US-010 | EP-01 | Autoatendimento do titular (exportar, corrigir, revogar consentimento, solicitar exclusão) | IAM-019 | M | M | mantida | ✔ |
| US-011 | EP-02 | Produto polimórfico: tipos, ciclo de vida, versionamento e metadados | CAT-001, CAT-002, CAT-003 | L | L | mantida | ✔ |
| US-012 | EP-02 | Ofertas, regras de acesso (vitalício/prazo) e cupons por produto | CAT-005, CAT-017, CAT-020 | M | M | mantida | ✔ |
| US-013 | EP-02 | Mídia de vitrine, categorias e coleções | CAT-004, CAT-009 | S | S | mantida | ✔ |
| US-014 | EP-02 | Busca e filtros do catálogo | CAT-010 | M | M | mantida |  |
| US-015 | EP-02 | Página pública de produto com SSR, dados estruturados, sitemap e imagens OG | CAT-011, CAT-012 | M | M | mantida | ✔ |
| US-016 | EP-02 | Guardião de Compliance v1 (termos proibidos, checklist de curso livre, fila de revisão e portão de publicação) | CAT-021, AIX-024 | L | L | mantida | ✔ |
| US-017 | EP-02 | Política de reembolso por produto e conteúdo gratuito com captura | CAT-018, CAT-019 | S | S | mantida | ✔ |
| US-018 | EP-02 | Página do instrutor e FAQ por produto | CAT-014, CAT-015 | S | S | mantida |  |
| US-019 | EP-03 | Estrutura curso, módulos e aulas com editor | LMS-001, LMS-002 | L | L | mantida | ✔ |
| US-020 | EP-03 | Progresso, retomada do ponto exato e conclusão | LMS-003 | M | M | mantida | ✔ |
| US-021 | EP-03 | Liberação gradual (drip) por data, dias ou conclusão | LMS-004 | S | S | mantida |  |
| US-022 | EP-03 | Quizzes: banco de questões, tipos, nota mínima e correção automática | LMS-008, LMS-009 | L | L | mantida | ✔ |
| US-023 | EP-03 | Certificado: regras, layout, PDF, código e QR, verificação pública e revogação | LMS-013, LMS-015, LMS-016, LMS-017 | L | L | mantida | ✔ |
| US-024 | EP-03 | Matrícula automática e manual, prazo de acesso, suspensão e cancelamento | LMS-023, LMS-024, LMS-025 | M | M | mantida | ✔ |
| US-025 | EP-03 | Painel do aluno (continuar, próximos passos, certificados, pedidos) | LMS-027 | M | M | mantida | ✔ |
| US-026 | EP-03 | Comentários e dúvidas por aula | LMS-020 | S | S | mantida |  |
| US-027 | EP-03 | Materiais complementares e downloads com controle de acesso | LMS-021 | S | S | mantida |  |
| US-028 | EP-03 | Portão de acessibilidade: publicação de vídeo exige legenda e transcrição | LMS-035 | S | S | mantida | ✔ |
| US-029 | EP-03 | Upload retomável, transcodificação adaptativa e player responsivo | MED-001, MED-002, MED-003 | L | L | mantida | ✔ |
| US-030 | EP-03 | Proteção de reprodução (URL assinada, restrição de domínio) e limite de streams | MED-004, MED-007 | M | M | mantida | ✔ |
| US-031 | EP-03 | Legendas automáticas, transcrição pesquisável e capítulos | MED-008, MED-009 | M | M | mantida | ✔ |
| US-032 | EP-03 | Leitor de e-book na web e PDF baixável com marca d'água | MED-011 | M | M | mantida |  |
| US-033 | EP-03 | Biblioteca de ativos, política de retenção e CDN com failover | MED-012, MED-019, MED-014 | S | S | mantida | ✔ |
| US-034 | EP-03 | Central de notificações (in-app e e-mail) com preferências e limites | ENG-008 | M | M | mantida | ✔ |
| US-035 | EP-04 | Checkout em 1 página, sessão de checkout, preço calculado no servidor e resumo pré-contratual | PAY-001, PAY-002, PAY-012 | L | L | mantida | ✔ |
| US-036 | EP-04 | Pagamento por Pix (QR, copia-e-cola, expiração e confirmação em tempo real) pelo provedor comprado | PAY-003 | M | L | compra (hip.) | ✔ |
| US-037 | EP-04 | Pagamento por cartão com tokenização, 3DS e parcelamento pelo provedor comprado | PAY-004, PAY-025 | M | L | compra (hip.) | ✔ |
| US-038 | EP-04 | Pagamento por boleto pelo provedor comprado | PAY-005 | S | M | compra (hip.) |  |
| US-039 | EP-04 | Pedido, máquina de estados, idempotência e webhooks do PSP | PAY-014, PAY-015 | L | L | mantida | ✔ |
| US-040 | EP-04 | Entrega automática, mensagens transacionais e página de agradecimento | PAY-016, PAY-017, PAY-018 | M | M | mantida | ✔ |
| US-041 | EP-04 | Cupons no checkout | PAY-007 | S | S | mantida |  |
| US-042 | EP-04 | Registro de aceite dos termos e antifraude básico | PAY-011, PAY-013 | M | M | mantida | ✔ |
| US-043 | EP-04 | Reembolso de 7 dias automático com estorno e revogação de acesso | PAY-010, PAY-022 | L | L | mantida | ✔ |
| US-044 | EP-04 | Ledger de dupla entrada | PAY-040 | L | L | mantida | ✔ |
| US-045 | EP-04 | E-mail transacional e higiene de entrega (SPF, DKIM, DMARC, supressão) | MKT-007 | M | M | mantida | ✔ |
| US-046 | EP-04 | Banner e gestão de consentimento de cookies | MKT-019 | S | S | mantida | ✔ |
| US-047 | EP-06 | Gateway de IA com orçamento, logs com redação de PII e kill switch | AIX-001, AIX-002, AIX-003, AIX-015 | L | L | mantida |  |
| US-048 | EP-06 | Prompts versionados, avaliações (evals) e guardrails | AIX-004, AIX-005, AIX-006 | L | L | mantida |  |
| US-049 | EP-06 | RAG: ingestão, indexação incremental e controle de acesso por direito | AIX-009, AIX-010 | L | L | mantida |  |
| US-050 | EP-06 | RAG: recuperação híbrida, citações e verificação de ancoragem | AIX-011 | L | L | mantida |  |
| US-051 | EP-06 | ApeX Tutor v1: modos, encaminhamento a humano, rótulo de IA e privacidade | AIX-016, AIX-018, AIX-007, AIX-008 | L | L | mantida |  |
| US-052 | EP-05 | Motor de fluxos interno: eventos, execução durável e idempotência | OPS-001, OPS-002 | L | L | mantida | ✔ |
| US-053 | EP-05 | NFS-e automática, cancelamento e regras fiscais por produto | OPS-009, OPS-010 | L | L | mantida | ✔ |
| US-054 | EP-05 | DSAR automatizado | OPS-029 | M | M | mantida | ✔ |
| US-055 | EP-05 | Retenção e guarda de logs; ficha acadêmica do aluno | OPS-032, OPS-022 | M | M | mantida | ✔ |
| US-056 | EP-05 | Painel administrativo mínimo, configurações e feature flags | OPS-035, PLT-011 | L | L | mantida | ✔ |
| US-057 | EP-05 | Esquema de eventos de produto e coleta com consentimento | DAT-001 | S | S | mantida | ✔ |
| US-058 | EP-05 | Multi-tenant com RLS e migrações sem indisponibilidade | PLT-001, PLT-014 | L | L | mantida | ✔ |
| US-059 | EP-05 | Catálogo de eventos de domínio e outbox | PLT-004 | M | M | mantida | ✔ |
| US-060 | EP-05 | Observabilidade, backups com restauração testada e CI/CD | PLT-012, PLT-013 | L | L | mantida | ✔ |
| US-061 | EP-00 | Design system v1: tokens e componentes da Fase 1 | — | L | L | mantida | ✔ |
| US-062 | EP-00 | Shell do aplicativo (aluno, painéis) e PWA básico | — | L | L | mantida | ✔ |
| US-063 | EP-00 | Testes ponta a ponta, carga, teste de invasão e auditoria de acessibilidade (portão de lançamento) | — | L | L | mantida | ✔ |
| US-064 | EP-17 | Conta de responsável: cadastro, verificação de maioridade e vínculo, consentimento parental com prova, painel de autorizações e acompanhamento | IAM-015, IAM-023 | L | — | nova | ✔ |
| US-065 | EP-18 | Domínio e tela de login personalizáveis por tenant (sobre o login único comprado) | IAM-022 | M | — | nova | ✔ |
| US-066 | EP-02 | Link público e incorporação (embed) de curso, com lista de domínios permitidos e UTM/afiliado | CAT-026 | S | — | nova |  |
| US-067 | EP-17 | Faixa etária por produto, revisada pelo Guardião, com bloqueio de venda a menor sem responsável | CAT-027 | M | — | nova | ✔ |
| US-068 | EP-17 | Compra por menor somente com autorização do responsável (por compra ou limite), com recusa e revogação | PAY-047 | M | — | nova | ✔ |
| US-069 | EP-17 | Salvaguardas de IA para menores: tutor com escopo restrito ao curso, sem perfilamento, retenção reduzida e sem agentes de venda (IA fica desligada para menores até esta história) | AIX-042 | M | — | nova |  |
| US-070 | EP-17 | RIPD de menores e de IA: modelo, registro e trava que impede abrir venda a menores sem RIPD concluído | OPS-040 | S | — | nova | ✔ |
| US-071 | EP-18 | Onboarding do criador: KYC/KYB pelo provedor, contrato eletrônico com aceite versionado e subconta de recebimento | OPS-025 | L | — | nova | ✔ |
| US-072 | EP-04 | Split de pagamento por regra de produto (criador/tenant, coprodutor, afiliado e plataforma) executado pelo provedor comprado e conciliado com o ledger | PAY-041 | L | — | nova | ✔ |
| US-073 | EP-04 | Retenção do repasse até o fim da garantia, repasses automáticos, extrato e comprovante | PAY-042, PAY-043 | M | — | nova | ✔ |
| US-074 | EP-05 | Integração do helpdesk comprado: tickets de todos os canais, categorias, SLAs, ligados ao perfil único e ao tenant | OPS-016 | M | — | nova | ✔ |
| US-075 | EP-18 | Domínios personalizados (CNAME com TLS automático) e white-label por tenant: tema, logo, cores e remetente de e-mail | PLT-009 | L | — | nova | ✔ |
| US-076 | EP-18 | Onboarding de tenant, autoatendimento ou assistido: organização, plano, domínio, marca e primeiro produto | PLT-019 | M | — | nova | ✔ |
| US-077 | EP-18 | Console da plataforma (super-admin): criar, suspender e encerrar tenants, ver uso, plano e cobrança, com auditoria | PLT-020 | L | — | nova | ✔ |
| US-078 | EP-18 | Planos, limites e entitlements por tenant (alunos ativos, armazenamento, minutos de vídeo, créditos de IA) | PLT-021 | M | — | nova | ✔ |
| US-079 | EP-18 | Billing da plataforma (licença de software): cobrança do tenant, medição de uso, inadimplência e bloqueio gradual (a Fase 1 pode começar com cobrança assistida) | PLT-010 | L | — | nova |  |
| US-080 | EP-00 | Base de i18n: catálogos de mensagens, preço como valor e moeda, formatação por locale e verificação no CI (só pt-BR e BRL ativos) | PLT-015, CAT-025 | M | — | nova | ✔ |
| US-081 | EP-00 | Testes de isolamento entre tenants, split e fluxo de menores (portão de lançamento) | — | M | — | nova | ✔ |

#### Esforço por épico

| Épico | Histórias | S | M | L | Pessoas-dia | Núcleo (pessoas-dia) |
|---|---:|---:|---:|---:|---:|---:|
| EP-00 | 5 | 0 | 2 | 3 | 61 | 61 |
| EP-01 | 10 | 2 | 6 | 0 | 56 | 56 |
| EP-02 | 9 | 4 | 3 | 2 | 70 | 54 |
| EP-03 | 16 | 5 | 7 | 4 | 136 | 116 |
| EP-04 | 14 | 3 | 6 | 5 | 135 | 127 |
| EP-05 | 10 | 1 | 4 | 5 | 111 | 111 |
| EP-06 | 5 | 0 | 0 | 5 | 75 | 0 |
| EP-17 | 5 | 1 | 3 | 1 | 43 | 35 |
| EP-18 | 7 | 0 | 3 | 4 | 84 | 69 |
| **Total** | **81** | **16** | **34** | **29** | **771** | **629** |

#### Esforço × capacidade

Pesos: S = 4, M = 8, L = 15 pessoas-dia. Capacidade = engenheiros × 5 dias × fator de foco (65%).

| Escopo | Pessoas-dia | Engenheiros | Capacidade em 17 semanas | Semanas necessárias | Engenheiros para 17 semanas (meta original) |
|---|---:|---:|---:|---:|---:|
| Fase 1 completa | 771 | 6 | 332 | 40 | 14.0 |
| Fase 1 completa | 771 | 4 | 221 | 59 | 14.0 |
| Somente o núcleo (primeira venda e entrega) | 629 | 6 | 332 | 32 | 11.4 |
| Somente o núcleo (primeira venda e entrega) | 629 | 4 | 221 | 48 | 11.4 |
| Fora do núcleo | 142 | 6 | 332 | 7 | 2.6 |
| Fora do núcleo | 142 | 4 | 221 | 11 | 2.6 |

#### Reconciliação com a estimativa anterior

| Item | Histórias | Pessoas-dia |
|---|---:|---:|
| Estimativa anterior (v1.0, 63 histórias) | 63 | 619 |
| Reduzidas por componente comprado (hipótese: nenhum fornecedor escolhido) | 5 | -22 |
| Absorvidas por componente comprado (hipótese) | 2 | -8 |
| Ampliadas pelo novo escopo (menores) | 1 | +4 |
| Histórias novas (white-label, menores, split, helpdesk, i18n) | 18 | +178 |
| **Estimativa atual** | **81** | **771** |

Núcleo (primeira venda e entrega): **492** → **629** pessoas-dia. Com 6 engenheiros e foco de 65%: **~32** semanas (antes ~25); Fase 1 completa **~40** semanas (antes ~32).
<!-- BACKLOG:END -->

### 4.1 Ondas de execução (núcleo)

Trabalho em paralelo, respeitando dependências. As semanas são relativas ao início da Fase 1 e **proporcionais à nova estimativa** (núcleo ~32 semanas); são uma proposta para discussão com a engenharia.

| Onda | Semanas | Foco | Histórias | Dependências |
|---|---|---|---|---|
| **1 — Fundação técnica** | 1–7 | Multi-tenant e RLS, CI/CD e observabilidade, eventos/outbox, motor de fluxos, design system, *shell*, **base de i18n**, eventos de produto | US-058, 059, 060, 052, 061, 062, 080, 057 | Spikes S-03, S-07, S-08; **B-09 (fornecedores)** |
| **2 — Tenants, identidade e catálogo** | 5–15 | **Login único comprado e login por tenant**, 2FA, consentimentos, papéis, **domínios e white-label, onboarding de tenant, console, planos e limites**, produto e ofertas, páginas SEO, Guardião v1 | US-001, 003–006, 008–010, 065, 075–078, 011–013, 015–017 | Onda 1; B-09 |
| **3 — Aprendizagem e mídia** | 9–20 | Cursos, progresso, quizzes, matrícula, painel do aluno, upload e player, proteção, legendas, notificações | US-019, 020, 022, 024, 025, 028–031, 033, 034 | Ondas 1–2; spike S-04 |
| **4 — Comércio e *split*** | 11–26 | Checkout, Pix, cartão (provedor comprado), pedidos e webhooks, entrega, aceite e antifraude, reembolso, ledger, **split, retenção e repasses**, **onboarding do criador (KYC e contrato)**, e-mail e cookies | US-035–037, 039, 040, 042–046, 072, 073, 071 | Ondas 1–2; **spikes S-01 e B-17** |
| **5 — Menores, certificado, fiscal e conformidade** | 17–31 | **Conta de responsável, faixa etária, compra de menor, RIPD**, certificado verificável, NFS-e, DSAR, retenção, painel admin, *helpdesk*, testes finais e de isolamento/*split*/menores, pentest, acessibilidade | US-064, 067, 068, 070, 023, 053–056, 074, 063, 081 | Ondas 3–4; **parecer B-03 e RIPD antes de vender a menores**; spike S-02, S-12 |
| **Primeira venda** | **~32** | Portão **G1** parcial: compras reais de baixo valor em ≥ 1 *tenant* de empresa e ≥ 1 de criador, reembolso, NFS-e e *split* automáticos | | |
| **6 — Complemento** | 33–40 | Tutor IA e salvaguardas para menores, busca, e-book, boleto, comentários, link público e *embed*, **billing da plataforma** (até lá, cobrança assistida) | US-002, 007, 014, 018, 021, 026, 027, 032, 038, 041, 047–051, 066, 069, 079 | Núcleo no ar |

## 5. Decisão Q-09: prazo × equipe × escopo

> **Decidido em 28–30/12/2026.** Fase 0 de 6 semanas para validar se empresas e criadores pagam; depois, núcleo com 6 engenheiros comprando login único, checkout com divisão de pagamento e suporte. Esta seção registra a decisão e as alternativas que o patrocinador ainda pode acionar.

| Opção | O que significa | Prazo da Fase 1 | Efeito no caixa (Doc 17) | Riscos |
|---|---|---|---|---|
| **Decidida — Fase 0 + núcleo com 6 engenheiros, comprando login único, *split* e suporte** | Orçamento só para a Fase 0; contratação do núcleo **condicionada ao G0** | **~40 semanas** (núcleo **~32**) com a estimativa atual (hipóteses de compra) | Doc 17 §3: só a Fase 0 está orçada; o restante é condicional | Esforço de compra **não comprovado** (RP-09); escopo novo maior que a economia; fornecedores ainda não escolhidos |
| **Alternativa B — Ampliar a equipe** | ~11 engenheiros para o núcleo em 17 semanas; ~14 para a Fase 1 completa | ~17 a 20 semanas | Equipe quase 2× maior na construção; **custo total maior**; fora do orçamento atual | Onboarding de muita gente nova; ganho de prazo menor que o proporcional |
| **Alternativa C — Cortar o escopo do núcleo** | Tirar do núcleo itens que não sejam de **primeira venda** (por exemplo, console avançado, onboarding autoatendido do tenant, onboarding do criador em fluxo próprio, adotando processo assistido) | Núcleo menor (a medir) | Menor custo de construção; mais trabalho manual | **Menos automação** no início; **exige decisão do patrocinador** — não é proposta desta especificação |
| **Alternativa D — Abrir a menores só depois** | Fase 1 só com adultos; menores na Fase 2 | Núcleo menor: o EP-17 soma 43 pessoas-dia (35 no núcleo) | Menor | **Contraria a decisão Q-02**; só entra se o parecer B-03 impuser |

> **Nota de prudência:** o relatório automático (§4) mostra que, com **6 engenheiros**, **não há folga**: qualquer atraso em fornecedor, parecer jurídico (B-03) ou integração de pagamento empurra a primeira venda. A cada mês a mais, o custo de equipe sem receita cresce (Doc 17).

## 6. Equipe

### 6.1 Composição proposta (Fase 1: 8 pessoas, 6 engenheiros — **contratação condicionada ao G0**)

| Papel | Qtd. | Responsabilidade |
|---|---:|---|
| Product Manager / Owner | 1 | Backlog, priorização, portões, relação com negócio e jurídico |
| UX/UI Designer | 1 | Pesquisa, design system, fluxos críticos, acessibilidade |
| **Tech Lead** | 1 | Arquitetura, ADRs, revisões, spikes, segurança |
| Engenheiros full-stack | 3 | Catálogo, LMS, checkout, painéis |
| Engenheiro de IA/dados | 1 | Gateway, RAG, avaliações, eventos e métricas |
| QA + DevOps/SRE | 1 | Automação de testes, CI/CD, observabilidade, carga, segurança |

**Fase 0 (4 pessoas, confirmada em 01/01/2027; a contratação e o orçamento final são fixados em B-13):** Product Manager/Owner, UX/UI, Tech Lead e **1 engenheiro full-stack**, para os *spikes*, a prototipagem e as entrevistas; o **jurídico (pareceres B-03 e B-17), o contador (B-10) e o DPO** entram como serviço contratado. **Os outros 4 engenheiros só são contratados depois do G0.**

**Terceirizados/parceiros:** jurídico (consultivo, contratos e pareceres), contador, DPO, produção de conteúdo/estúdio, *pentest*, **fornecedores comprados (login único, pagamento com *split*, *helpdesk*)**.

### 6.2 Crescimento por fase (cenários genéricos do Doc 17)

| Fase | Pessoas | Entradas |
|---|---:|---|
| 0 | 4 | Fase 0 (composição acima) |
| 1 | 8 | Composição acima, **depois do G0** |
| 2 | 10 | + Growth/marketing; + Suporte e operações |
| 3 | 12 | + Curadoria pedagógica; + Comercial B2B |
| 4 | 14 | + Engenheiro de plataforma/marketplace; + Sucesso do cliente/instrutores |

> No **cenário-alvo** do Doc 17 a equipe **permanece em 8**: operação e crescimento são sustentados por automação, fornecedores e terceirização. Isso é uma **condição a provar** (C5), não uma previsão.

## 7. Riscos e dependências do projeto

> Continuam valendo os riscos **R-01…R-15** do [Doc 04](04-prd.md) §8 e **RJ-01…RJ-15** do [Doc 16](16-juridico-compliance.md) §11. Os riscos de **execução do projeto** abaixo usam o prefixo **RP-** (antes numerados R-13…R-20, que passaram a identificar riscos do PRD).

| ID | Risco | Prob. | Impacto | Mitigação | Dono |
|---|---|---|---|---|---|
| RP-01 | **Capacidade de engenharia insuficiente** para o escopo (771 pessoas-dia na Fase 1; 629 no núcleo) | **Alta** | Alto | Decisão Q-09; núcleo × complemento; *buy-over-build*; opções B, C e D do §5 | Patrocinador/TL |
| RP-02 | Estimativas grosseiras subestimam integração com PSP, fiscal e vídeo | Média | Alto | Spikes S-01…S-05; reestimar após Fase 0 | TL |
| RP-03 | Dependência de pessoa-chave (TL) | Média | Alto | Documentação, ADRs, revisão em pares, par técnico | TL |
| RP-04 | Aprovação do PSP/WhatsApp/emissor fiscal demora | Média | Médio | Abrir contas na Fase 0; plano B de fornecedor | Financeiro/TL |
| RP-05 | Catálogo inicial insuficiente no lançamento | Média | Alto | Contratar conteúdo cedo; instrutores convidados; Studio | Produto |
| RP-06 | Custo de IA/vídeo/ao vivo acima do orçado | Média | Médio | FinOps, orçamentos por agente, créditos (Doc 08 §11) | TL |
| RP-07 | Mudança de decisão sobre marca depois de investir em identidade | Média | Médio | Decidir B-02 antes de registrar domínio/peças | Patrocinador |
| RP-08 | Atrasos acumulam custo de equipe sem receita | Alta | Alto | Marcos curtos, portões, priorização do núcleo (Doc 17 §5.4 mede o custo de atraso do modelo B2C legado) | PM |
| RP-09 | **A economia de esforço por compra (−30 pessoas-dia assumidos) não se confirma** — nenhum fornecedor escolhido; integração, white-label por tenant e contratos podem custar mais | Média | Alto | B-09 e *spikes* S-01, S-07, S-11 antes do G0; reestimar com o fornecedor escolhido | TL |
| RP-10 | **Parecer B-03 muda o método de verificação de idade ou a idade mínima** depois que a engenharia começou | Média | Alto | B-03 na Fase 0; US-008 e US-064 isoladas atrás de interfaces; nenhuma venda a menores antes do parecer | Jurídico/TL |

**Dependências externas:** D1 PSP aprovado · D2 *templates* de WhatsApp aprovados (Fase 2) · D3 emissor de NFS-e (obrigatória para optantes do Simples a partir de 01/11/2026, conforme fontes consultadas; confirmar) · D4 marca (**ApeX, marca única**) consultada no INPI · **D5 parecer B-03 e minutas B-17** · **D6 fornecedores comprados contratados (B-09)**.

## 8. Definição de pronto e de preparado

**Definition of Ready (história)**
- Requisitos (RF) e critério de aceite (Gherkin para fluxos críticos) vinculados · desenho de UX aprovado · dependências identificadas · estimativa feita · riscos de segurança/privacidade avaliados.

**Definition of Done (história)**
- Código revisado e testado (unidade + contrato; e2e nos fluxos críticos) · sem vulnerabilidades críticas/altas abertas · acessibilidade verificada (WCAG 2.2 AA nas telas novas) · métricas, logs e alertas instrumentados · documentação e *runbook* atualizados · *feature flag* e *rollback* testados · critérios de aceite demonstrados ao PM.

## 9. Cerimônias e governança

| Cerimônia | Frequência | Observação |
|---|---|---|
| Planejamento de sprint | Quinzenal | Sprints de 2 semanas; ~16 sprints na Fase 1 |
| Revisão e retrospectiva | Quinzenal | Demonstração ao patrocinador |
| Revisão de arquitetura | Quinzenal | ADRs novos ou alterados |
| Revisão de riscos | Quinzenal | RAID atualizada |
| **Portões G0–G4** | Fim de cada fase | Critérios do Doc 17 §6; decisão de continuar, ajustar ou parar |
| Revisão jurídica/compliance | Mensal | Doc 16; termos; lista do Guardião |
| Revisão de custos (FinOps) | Mensal | IA, vídeo, ao vivo, PSP |
