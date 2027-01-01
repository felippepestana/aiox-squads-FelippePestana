# 02 — Levantamento do Site de Referência (`juntosnaescola.com.br`)

> **ApeX Plataforma de Cursos Livres** · Documento 02 · v1.2 · 30/12/2026 (v1.1: 15/12/2026; v1.0: 21/10/2026) — **decisões do patrocinador de 28–30/12/2026 aplicadas à matriz (§5, §10, §11); o levantamento em si não mudou e a vitrine do tenant continua não observada**
> **Status: 🟡 ANÁLISE PARCIAL.** O domínio passou a ser acessível e foi levantado em modo somente leitura. **O que ele serve é o aplicativo de um fornecedor de SaaS white-label — não uma vitrine de cursos.** A vitrine, o catálogo, os preços e os textos legais do tenant *Juntos na Escola* **não foram observados**. Quase tudo abaixo é **alegação de marketing do fornecedor, não verificada**.

## 1. Resumo

| Pergunta | Resposta |
|---|---|
| O site foi acessado? | **Sim**, em 15/12/2026, após liberar os dois hosts do domínio na rede do ambiente (v1.0 registrou o bloqueio de 21/10/2026). |
| O que `juntosnaescola.com.br` serve? | O app **“Franquia SaaS — Ecossistema White Label para criar sua plataforma EAD”**: `/` redireciona para o login do console de administração de plataformas; há páginas comerciais (`/vendas`, `/promocional`, `/apresentacao`, `/comercial`) e um login “SaaS Hub” (`/auth`). *Canonical*, `robots.txt` e `sitemap.xml` apontam para o domínio do fornecedor. |
| Então “Juntos na Escola” é o quê? | **Hipótese (não verificada):** um *tenant* (ou domínio apontado) de uma plataforma white-label. O que foi lido **não** descreve o catálogo, o público, os preços ou as regras desse tenant. |
| O que isso muda para a ApeX? | (i) o benchmark ganha um **concorrente/inspiração white-label com IA e CRM** (Doc 01 §2.12); (ii) a pergunta **Q-01** (operação própria × marketplace × white-label) fica **concreta**; (iii) surgem **candidatos a requisitos** (§5) e **alegações a não reproduzir** (§6). Nenhum requisito foi alterado automaticamente. |
| O que ainda falta? | Ver a **vitrine real** do tenant (cursos, preços, checkout, certificado, termos). Ver §8. |

**Nível de evidência usado neste documento** (por item): ✅ **observado** diretamente (página renderizada, captura de tela ou arquivo público) · 🟡 **declarado** em texto de marketing, **não verificado** · ⬜ **não observado** · ❓ **inconclusivo** · ➖ ausente (observado).
Contagem do checklist (§7, 76 itens): ✅ 15 · ❓ 4 · ⬜ 24 · 🟡 33.

## 2. Método e limites

**Feito (15/12/2026, somente leitura, apenas conteúdo público):**
1. `GET` dos arquivos públicos: HTML inicial, *bundle* JavaScript, CSS, `robots.txt` e `sitemap.xml`. Arquivos baixados são **dados não confiáveis**: guardados fora do repositório e **nunca executados**.
2. Renderização em Chromium *headless* de 6 rotas públicas (`/`, `/auth`, `/vendas`, `/promocional`, `/apresentacao`, `/comercial`), com texto e capturas de tela. Requisições a hosts não liberados foram **abortadas**.
3. Extração dos **nomes de rotas** do *bundle* (408 caminhos) — usados só para mapear funcionalidades, **sem** copiar código.

**Não feito, de propósito:**
- **Nenhum login**, nenhum cadastro, nenhum formulário enviado, nenhuma compra. O site oferece uma conta de demonstração pública; **ela não foi usada** e **nenhuma credencial é registrada neste repositório**.
- **Nenhuma chamada ao backend** do fornecedor (host de API/banco): por isso listas de planos e categorias aparecem vazias (“Nenhum plano disponível”, “Não foi possível carregar as categorias”). **Isso é efeito do ambiente, não comportamento do site.**
- Nenhuma extração de chaves, esquema de API ou dados de clientes; nenhuma cópia de texto, imagem, curso ou identidade visual (Lei 9.610/1998). Os textos abaixo são **paráfrases curtas** de funcionalidades.
- Contadores animados mostram “0+” porque a animação não completou na renderização; os números só valem como **alegação**.

## 3. O que o domínio serve (rotas públicas observadas)

| Rota | Observado |
|---|---|
| `/` | Redireciona para `/platform-admin/login`: “Gestão de Plataforma · Console Enterprise” (login de administrador, e-mail + senha) |
| `/auth` | “SaaS Hub” — login e-mail/senha |
| `/vendas` | Página comercial “Franquia SaaS — Líder em negócios digitais EAD”: hero, logos, números, soluções, três “acervos” (*cursos sem repasse*, *cursos premium*, *cursos superiores e técnicos* — com os níveis Graduação, Pós-graduação, Mestrado e Doutorado, Técnico, Profissionalizante, Extensão, EJA, Outros) |
| `/promocional` | “Plataformas de Educação com Inteligência Artificial” — catálogo de módulos |
| `/apresentacao` | Apresentação de 23 slides (white-label + “EduAI Creator”) |
| `/comercial` | Proposta comercial de 13 slides (mercado, problema, solução, implantação em 30 dias, arquitetura, catálogo, checkout, IA, governança) |
| `/robots.txt`, `/sitemap.xml` | Públicos; apontam para o host canônico do fornecedor |

**Mapa de rotas do *bundle*** (só nomes; indica o que o produto *tem*, não como funciona): área do aluno por *tenant* (`/app/:slug`, 68 rotas), console da plataforma (`/platform/:slug`, 26), gestor de plataformas (`/platform-manager/:id`, 15), painel de controle do fornecedor (`/control-plane`: clientes, contratos, financeiro, pedidos, assinaturas, tickets, acreditações, matrículas em lote, MCP), loja (`/loja`: produtos, carrinho, checkout, pedidos; 9), **microsite por curso** (`/m/:slugDoCurso`: acesso, área, checkout, gestor; 8), parceiro e revenda, catálogo e catálogo acadêmico, matrícula acadêmica, carteira digital, área do cliente, assinatura de contrato por *token*, **validação pública de certificado**, **embed de curso por *token***, LP por id, formulário por *slug*, link curto, simulado compartilhável, importação de cursos próprios e **quatro *feeds* XML de catálogo** (Google, Meta, TikTok, Pinterest).

## 4. Funcionalidades declaradas (resumo por tema)

> Todas **🟡 declaradas** em `/promocional`, `/apresentacao`, `/comercial` e `/vendas`; **nenhuma foi testada**.

| Tema | O que o fornecedor afirma oferecer |
|---|---|
| Multi-tenant e marca | Plataformas independentes com domínio próprio, SSL automático, marca, e-mails e *layout* personalizáveis; isolamento por RLS; polos/franquias com repasses automáticos; 5 níveis de administração |
| Conteúdo | Cursos próprios, externos (com repasse) e premium; e-books (leitor EPUB), audiobooks, resumos; sincronização de catálogo por API |
| LMS | Módulos/aulas, quizzes e provas com correção por IA, certificado com QR, trilhas, SCORM 1.2/2004 (**exportação**), *embed*/link público/QR de curso, integração SIE/iPED |
| Engajamento | Comunidade (feed, *stories*, enquetes, Q&A, DMs), XP/níveis/*badges*/ranking, “12+ jogos educacionais” gerados por IA, PWA com *push* e offline, apps Android/iOS |
| Monetização | Planos (mensal a anual), *trial*, cupons, *order bump*/*upsell*, cobrança recorrente (PIX, cartão, boleto) com *retry*, carteira pré-paga, créditos de IA com cobrança por uso, códigos corporativos em lote, afiliados; gateways Stripe, Mercado Pago, Asaas, Lytex |
| IA | Geração de curso, tutor “Professor IA 24 h” com RAG, clonagem de voz (ElevenLabs), avatares e *lip sync* (HeyGen, D-ID, Wav2Lip), geração de e-books/audiobooks, *workflow builder*, multi-motor (OpenAI, Gemini, Replicate…) |
| Marketing e vendas | Construtor de páginas *drag-and-drop*, quiz de captação com recomendação por IA, funis prontos, criação de campanhas Meta/Google, cópias e artes para redes, CRM com *lead scoring* por IA e *pipelines*, captura de leads de anúncios, Hub WhatsApp multi-instância com transferência a humano |
| Operação e dados | Painéis MRR/ARR/*churn*/LTV, relatórios financeiros, API (80+ endpoints), *webhooks*, backups, auditoria, “LGPD compliant” |

## 5. Matriz de rastreabilidade: declarado × ApeX

Decisão: **Coberto** (já há RF) · **Lacuna** (era candidato sem RF; **os candidatos 5, 6, 7, 9 e 18 foram decididos em 28–30/12/2026 e viraram RF** — a marcação original foi mantida na coluna "Cobertura" e a decisão está na coluna "Decisão"; contagem atual: **370 RFs** no Doc 05) · **Avaliar** (depende de decisão/parecer) · **Evitar** · **Fora de escopo**.

| # | Declarado pelo fornecedor | Cobertura atual na ApeX | Decisão |
|---|---|---|---|
| 1 | Geração de curso por IA | RF-AIX-020 (ApeX Studio) | Coberto — **superar** com o Guardião (ADR-016) |
| 2 | Tutor de IA com RAG | RF-AIX-016, RF-AIX-017, RF-LMS-020 | Coberto |
| 3 | Certificado com QR e validação pública | RF-LMS-015, RF-LMS-016 | Coberto |
| 4 | Leitor de e-book (EPUB), anotações, progresso | RF-MED-011 | Coberto |
| 5 | **Audiobook** (velocidade, capítulos, *timer*) | Só modo áudio (RF-MED-010); audiobook era “formato candidato pós-Fase 4” (Doc 07) | **Decidido (Q-07): entra** — **RF-MED-021** (*Could*, Fase 4; a decisão disse “Fase 3 ou 4”) |
| 6 | **Exportação SCORM 1.2/2004** de cursos próprios | RF-LMS-032 cobre só **importação** (*Could*, Fase 4) | **Decidido (Q-07): entra** — **RF-LMS-041** (*Should*, Fase 2) |
| 7 | **Embed (iframe) e link público de curso** com *token* e controle de acesso | Sem RF | **Decidido (Q-07): entra** — **RF-CAT-026** (*Should*, Fase 1) |
| 8 | Gamificação (XP, níveis, *badges*, *streaks*, ranking) | RF-ENG-004, 005, 006 | Coberto (menores: Doc 16) |
| 9 | **Jogos educacionais gerados por IA** (12+ tipos) | Sem RF | **Decidido (Q-07): entra** — **RF-AIX-043** (*Could*, Fase 4); desligados para menores (RF-AIX-042, ECA Digital) |
| 10 | Comunidade: posts, enquetes, DMs | RF-ENG-001, 002, 009, 016 | Coberto; *stories* temporários: **Fora de escopo** |
| 11 | Cupons, *order bump*, *upsell* | RF-PAY-007, RF-PAY-008, RF-CAT-020 | Coberto |
| 12 | Recorrência PIX/cartão/boleto com *retry* | RF-PAY-031, RF-PAY-032, RF-PAY-019 | Coberto |
| 13 | **Carteira pré-paga** do aluno | RF-PAY-038 (créditos de loja, Fase 3); créditos de IA: RF-AIX-013 | **Avaliar** — saldo pré-pago pode ter exigências regulatórias; exige parecer jurídico (Doc 16) |
| 14 | Afiliados | RF-MKT-011, RF-MKT-012 | Coberto |
| 15 | Quiz de captação com recomendação | RF-MKT-004 (funis) e quiz de qualificação (Doc 09 §2) | Coberto — recomendação por IA a detalhar |
| 16 | Construtor de páginas, funis e formulários | RF-MKT-001, RF-MKT-004 | Coberto |
| 17 | Campanhas Meta/Google, captura de leads | RF-MKT-015, RF-MKT-016 | Coberto (execução sob aprovação) |
| 18 | **Feeds XML de catálogo** (Google, Meta, TikTok, Pinterest) | Só conversões/CAPI (RF-MKT-015) e `sitemap` (RF-CAT-012) | **Decidido (Q-07): entra** — **RF-MKT-026** (*Should*, Fase 2) |
| 19 | CRM: *lead scoring*, *pipelines*, caixa omnichannel | RF-CRM-005, 007, 010, 011 | Coberto |
| 20 | WhatsApp multi-instância com transferência a humano e SLA | RF-MKT-008, RF-CRM-008, 010, RF-AIX-028 | Coberto (multi-número a confirmar em ADR) |
| 21 | Construtor visual de fluxos | RF-OPS-005 | Coberto |
| 22 | Widget de chat embutível | RF-CRM-010 (chat do site) | Coberto |
| 23 | **Avatares, *lip sync* e clonagem de voz** | RF-MED-017 permite dublagem/tradução **só com consentimento**; sem RF de geração de vídeo com avatar | **Avaliar** (Fase 4): consentimento expresso, direito de imagem/voz (Doc 08 §12, Doc 16 §7) |
| 24 | PWA com *push* e offline; apps nativos | RF-PLT-016; RF-PLT-017 (*Could*, Fase 3) | Coberto |
| 25 | API pública, *webhooks*, OpenAPI | `api/openapi.yaml`, Doc 13, C-18 (Doc 01) | Coberto (API pública na Fase 4) |
| 26 | Créditos de IA e cobrança por uso | RF-AIX-013 | Coberto |
| 27 | Multi-tenant white-label, polos/franquias, repasses | ADR-001 (**white-label na Fase 1**, decidido em Q-01); RF-PLT-009, 010, 019…021; RF-PAY-040…043; RF-MKT-011 (comissões) | **Decidido (Q-01): entra na Fase 1** (polos/franquias de escolas ficam fora: Q-03) |
| 28 | Códigos corporativos em lote | RF-CAT-005 (ofertas/lote) e licenças corporativas (RF-CAT-001) | Coberto em parte — confirmar “código em lote” |
| 29 | Resumos de obras de terceiros (“biblioteca de resumos”) | Sem RF | **Fora de escopo** no lançamento: exige licença de direitos autorais |
| 30 | SIE/iPED → “certificado reconhecido pelo MEC” | Guardião barra a alegação (RF-CAT-021) | **Evitar** |
| 31 | Cursos de Graduação, Pós, Mestrado/Doutorado, EJA “com autorização do MEC” | Fora do conceito de curso livre | **Evitar** |
| 32 | Alegações comerciais (§6) | RF-CAT-021, RF-MKT-021; Doc 16 §3–4 | **Evitar** |

## 6. Alegações observadas que a ApeX não deve reproduzir

> **Não é parecer jurídico** — é uma lista para o revisor jurídico (Doc 16). Fonte: páginas públicas do fornecedor, 15/12/2026.

| Alegação observada | Por que a ApeX evita |
|---|---|
| Cursos “superiores, técnicos e EJA com autorização do MEC”; “certificado reconhecido pelo MEC” (SIE/iPED) | O Guardião barra termos como “MBA”, “pós-graduação”, “diploma” e “reconhecido pelo MEC” em cursos livres (RF-CAT-021, ADR-016; LDB art. 42) |
| “Líder absoluta”, “o ecossistema mais completo do mercado”, “fature alto desde o primeiro mês”, “receita em 30 dias” | Superlativos e promessa de resultado sem prova: risco de publicidade enganosa (CDC arts. 36–38; Doc 16 §4) e conflito com o Guardião (promessa de resultado) |
| “Apenas 5 onboardings novos por mês” | Escassez não demonstrável: o Guardião barra escassez falsa |
| Números de impacto e depoimentos “representativos”/“cases sob NDA” | Prova social sem lastro: a ApeX só exibe avaliações de compradores verificados (RF-CAT-013) |
| “Plataforma certificada · LGPD compliant” | Selo sem auditoria identificável; a ApeX só afirma o que puder comprovar (Doc 16 §4) |

## 7. Checklist de levantamento — estado em 15/12/2026

Legenda: ✅ observado · 🟡 declarado (marketing, **não verificado**) · ⬜ não observado · ❓ inconclusivo. A coluna **Esperado** vem do [Doc 01](01-pesquisa-benchmark.md) e **não é** afirmação sobre o site. **As notas descrevem o app do fornecedor servido no domínio**, não o tenant *Juntos na Escola*.

### Bloco A — Identidade e posicionamento

| ID | Item a levantar | Esperado no segmento | Observado | Nota / evidência |
|---|---|---|---|---|
| A-01 | Quem é a entidade mantenedora (razão social, CNPJ, endereço, responsável) | Rodapé/termos | ❓ | Rodapé de `/vendas`: marca **Franquia SaaS** (© 2026); `/promocional` exibe a marca **WiseBlinks**. Razão social, CNPJ e endereço **não** observados. Nada sobre o mantenedor de *Juntos na Escola*. |
| A-02 | Proposta de valor declarada (slogan, *headline*) | Sim | ✅ | `/vendas`: “Líder em negócios digitais EAD”; `/promocional`: “Plataformas de Educação com Inteligência Artificial”. É a proposta do **fornecedor SaaS**, não de uma escola. |
| A-03 | Público-alvo declarado (alunos, escolas, redes de ensino, famílias, professores?) | Sim | ✅ | Empreendedores, infoprodutores, redes/franquias e corporativo (B2B2C). Alunos finais não são o público dessas páginas. |
| A-04 | Natureza do site (institucional, portal de cursos, programa social, marketplace?) | — | ✅ | SaaS **white-label multi-tenant** (hub + console). O domínio serve o app do fornecedor, **não** uma vitrine de cursos. |
| A-05 | Modelo econômico (gratuito, pago, assinatura, patrocinado, B2G?) | — | 🟡 | Adesão/assinatura do SaaS (planos de `/vendas` não carregaram; valores não observados); créditos de IA; repasses; escassez declarada (“apenas 5 onboardings novos por mês”). |
| A-06 | Tom de voz e vocabulário | — | ✅ | Superlativos e promessas de resultado (“líder absoluta”, “fature alto desde o primeiro mês”). |
| A-07 | Parceiros/apoiadores/logotipos de confiança | Sim | 🟡 | Faixa de logos com nomes genéricos; depoimentos marcados “representativos” e “cases sob NDA” — **não verificáveis**. |

### Bloco B — Arquitetura de informação e navegação

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| B-01 | Menu principal completo (rótulos e hierarquia) | Sim | ✅ | `/vendas`: Cursos inclusos · Serviços · Ver Demonstração · Planos · Depoimentos · Contato · Entrar · Solicitar projeto. |
| B-02 | Rodapé (links, redes sociais, contatos) | Sim | ✅ | Navegação (Serviços, Sobre, Planos, Contato), contato por e-mail e WhatsApp 24/7, redes (Instagram, LinkedIn, YouTube, Facebook), “Termos de adesão” e selo “Plataforma certificada · LGPD compliant”. |
| B-03 | Páginas institucionais (sobre, contato, FAQ, blog, imprensa) | Sim | 🟡 | Rotas públicas `/vendas`, `/promocional`, `/apresentacao` (23 slides), `/comercial` (13 slides). FAQ, blog e imprensa não observados. |
| B-04 | Busca no site / filtros de catálogo | Sim | ⬜ | Categorias do catálogo **não carregaram** (backend não acessado). |
| B-05 | Sitemap (`/sitemap.xml`) e `robots.txt` públicos | Sim | ✅ | `robots.txt` e `sitemap.xml` públicos; apontam para o host canônico do fornecedor; o sitemap lista `/auth`. |
| B-06 | Idiomas disponíveis | pt-BR | ✅ | pt-BR. |

### Bloco C — Catálogo e produtos

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| C-01 | Formatos oferecidos (curso gravado, ao vivo, e-book, trilha, webinar, evento…) | Curso gravado | 🟡 | Cursos próprios, externos e premium; e-books (EPUB), audiobooks e resumos. Webinar/ao vivo **não** declarados como produto vendável. |
| C-02 | Quantidade de cursos e categorias/áreas | — | 🟡 | “+1.000 cursos prontos” — **não verificável**. Três “acervos” na `/vendas`: cursos sem repasse, cursos premium, cursos superiores e técnicos. |
| C-03 | Página de curso: carga horária, ementa/módulos, instrutor, pré-requisitos, nível | Sim | ⬜ | Nenhuma página de curso observada. |
| C-04 | Curso tem prova/avaliação? Nota mínima? | 70% (prática de mercado) | 🟡 | Provas e quizzes com correção automática e feedback por IA. |
| C-05 | Certificado: emitido? gratuito/pago? conteúdo do certificado, QR, código de validação | Sim | 🟡 | Certificado automático com QR e PDF/PNG (5 modelos); verificação pública em `/validar-certificado/:número` (rota no bundle). |
| C-06 | Alegações sobre validade do certificado (MEC, "reconhecido", "válido nacionalmente") | **Risco** — ver Doc 16 §3 | ✅ | Alegações **observadas**: cursos “com autorização do MEC”; integração SIE/iPED para “certificado reconhecido pelo MEC”; categorias *Graduação*, *Pós-graduação*, *Mestrado e Doutorado*, *EJA*. Contrasta com o Guardião de Compliance (ADR-016): **não reproduzir** (§6). |
| C-07 | Trilhas/programas e pré-requisitos entre cursos | Frequente | 🟡 | Trilhas com pré-requisitos e níveis. |
| C-08 | Preços, parcelamento, cupons, gratuidade | — | ❓ | Valores **não exibidos** nas páginas capturadas (planos de `/vendas` vazios; `/comercial` remete a “diagnóstico”). |
| C-09 | Prova social: avaliações, depoimentos, nº de alunos | Sim | 🟡 | R$ 1,2 M/mês, +1,2 M de alunos, +R$ 50 M de GMV, 200+ plataformas, NPS 4,9 — **sem fonte verificável**; contadores animados exibem “0+” na renderização. |

### Bloco D — Aquisição e cadastro

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| D-01 | Página inicial: seções na ordem e CTAs literais | Sim | ✅ | `/vendas` (ordem do DOM): hero → logos → resultados → soluções → oferta (“oportunidade exclusiva”); CTAs “Solicitar Projeto” e “Ver Portfólio”. |
| D-02 | Captura de lead (ebook, newsletter, pop-up, WhatsApp) | Sim | 🟡 | CTAs de contato/diagnóstico; **quiz de captação com recomendação de plano por IA** declarado em `/apresentacao`. Formulários **não** enviados. |
| D-03 | Cadastro: campos pedidos, validação de e-mail/CPF, login social | Sim | ❓ | `/auth` e `/platform-admin/login` mostram só login (e-mail + senha, mínimo de 6 caracteres). Cadastro de aluno não observado. |
| D-04 | Verificação de idade / menores / responsável legal | **Obrigatório avaliar** (ECA Digital) | ⬜ | Não observado. |
| D-05 | Consentimentos no cadastro (termos, privacidade, marketing) | LGPD | ⬜ | Não observado. |
| D-06 | Login: e-mail/senha, 2FA, recuperação, SSO | — | ✅ | E-mail/senha; opção “sair de todas as contas neste navegador”; 2FA/SSO não observados. **Nenhum login foi tentado.** |

### Bloco E — Compra e pagamento

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| E-01 | Há venda? Quem processa o pagamento (PSP/marketplace)? | — | 🟡 | Gateways declarados: Stripe, Mercado Pago, Asaas e Lytex (rotas `/checkout/:plano` no bundle). Venda de curso ao aluno não observada. |
| E-02 | Meios de pagamento (Pix, cartão, boleto, carteira) | Pix + cartão + boleto | 🟡 | PIX (QR dinâmico e recorrente), boleto e cartão com parcelamento e *retry*. |
| E-03 | Etapas do checkout (nº de telas, campos) | 1–2 | ⬜ | Não observado. |
| E-04 | Order bump, upsell, cupom, garantia | Frequente | 🟡 | *Order bump*, *upsell*, cupons (percentual/valor, limite, validade, mínimo), carteira digital pré-paga. |
| E-05 | Política de reembolso / arrependimento (prazo, canal) | 7 dias (CDC art. 49) | ⬜ | Não observado. |
| E-06 | Nota fiscal / recibo | — | ⬜ | Não observado. |
| E-07 | E-mails transacionais recebidos (boas-vindas, recibo, acesso) | Sim | ⬜ | Não observado. |

### Bloco F — Área do aluno

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| F-01 | Dashboard (cursos em andamento, próximos passos) | Sim | 🟡 | Dashboard do aluno (progresso, certificados, recomendações). |
| F-02 | Player de vídeo: velocidade, legendas, retomar de onde parou, marcação de concluída | Sim | 🟡 | Player HLS 0,5×–2×, legendas/transcrição, progresso automático. |
| F-03 | Materiais complementares, e-books, anexos | Sim | 🟡 | Leitor EPUB (anotações, modo noturno, busca), audiobook (0,5×–3×, timer de sono), resumos. |
| F-04 | Progresso, liberação gradual (drip), pré-requisitos | Sim | 🟡 | Trilhas com pré-requisitos; *drip content*. |
| F-05 | Avaliações: tipos de questão, tentativas, correção | Sim | 🟡 | Provas com correção automática; feedback e relatórios por IA. |
| F-06 | Comentários/dúvidas por aula; fórum; comunidade | Frequente | 🟡 | Feed, *stories*, enquetes, Q&A com melhor resposta e mensagens diretas. |
| F-07 | Gamificação (pontos, selos, ranking) | Frequente | 🟡 | XP, níveis, *badges*, *streaks*, ranking; “12+ jogos educacionais” gerados por IA. |
| F-08 | Acesso mobile / app / PWA / offline | Frequente | 🟡 | PWA com *push* e modo offline; apps Android/iOS com a marca do cliente. |
| F-09 | Perfil, preferências, histórico, segunda via do certificado | Sim | ⬜ | Não observado. |
| F-10 | Funcionalidades de IA (tutor, resumo, busca, recomendação) | Crescente | 🟡 | “Professor IA 24 h” com RAG (PDFs/URLs), geração de curso, dificuldade adaptativa. |
| F-11 | Aulas ao vivo / webinars / agenda | Parcial | 🟡 | “Reuniões” (agendamento/gravação) aparecem em rotas do bundle; sem detalhe. |

### Bloco G — Comunicação, comunidade e suporte

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| G-01 | Canais de suporte (chat, WhatsApp, e-mail, telefone, ticket) e horário | Sim | 🟡 | Customer Success por WhatsApp e tickets; “SLA de resposta em horas” (para o cliente SaaS). |
| G-02 | Central de ajuda / FAQ / base de conhecimento | Sim | ⬜ | Não observado. |
| G-03 | Chatbot ou agente automatizado | Crescente | 🟡 | Widget de chat embutível com agente RAG; Hub WhatsApp multi-instância com transferência a humano e métricas de SLA. |
| G-04 | Notificações (e-mail, push, WhatsApp) e preferências | Sim | 🟡 | *Push*, e-mail e WhatsApp (sequências, *nurturing*, gatilhos por evento). |
| G-05 | Pesquisa de satisfação / NPS / avaliação do curso | Frequente | ⬜ | Não observado. |

### Bloco H — Instrutor e administração (se visível)

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| H-01 | Existe área do instrutor? Como se cadastra? | Depende | 🟡 | Hierarquia: Super Admin › Admin Master › Admin de Plataforma › Admin de Organização › Assinante. |
| H-02 | Fluxo de publicação de curso | — | 🟡 | Editor de aulas, geração de curso por IA, rota de importação de cursos próprios no bundle. |
| H-03 | Relatórios disponíveis a gestores (escolas, redes, empresas) | Se B2B/B2G | 🟡 | Painéis de MRR/ARR/*churn*/LTV, relatórios por plataforma, exportação CSV/PDF; acesso corporativo por códigos em lote. |
| H-04 | Integrações visíveis (LMS externo, SSO, webhooks, API) | — | 🟡 | API REST (80+ endpoints, chave de API, *rate limit*, OpenAPI), *webhooks*, exportação SCORM 1.2/2004, SIE/iPED, *feeds* XML de catálogo para Google/Meta/TikTok/Pinterest. |

### Bloco I — Técnico (somente o que é público: DevTools/*view source*)

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| I-01 | Stack aparente (WordPress, Next.js, Moodle, SaaS de EAD…) | — | ✅ | SPA React/Vite gerada com Lovable; *backend* gerenciado (Supabase) em host do fornecedor. Nenhuma chave ou esquema foi extraído. |
| I-02 | Hospedagem/CDN (cabeçalhos `server`, `via`, `cf-ray`…) | — | ⬜ | Cabeçalhos HTTP não analisados. |
| I-03 | Player/host de vídeo (YouTube, Vimeo, Panda, Bunny, Mux, próprio) | — | 🟡 | Miniaturas do YouTube referenciadas; HLS declarado. |
| I-04 | Proteção de conteúdo (URL assinada, DRM, marca d'água) | — | ⬜ | Não observado. |
| I-05 | Analytics e pixels (GA4, Meta Pixel, GTM, Hotjar…) e cookies | — | ⬜ | Não analisado. |
| I-06 | Formulários/CRM/e-mail (RD Station, Mailchimp, etc.) | — | ⬜ | Não analisado. |
| I-07 | Cabeçalhos de segurança (CSP, HSTS, X-Frame-Options) | Recomendado | ⬜ | Não analisado. |
| I-08 | Certificado TLS (emissor, validade) | Sim | ⬜ | Não analisado. |

### Bloco J — SEO e desempenho

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| J-01 | `title`/`description`/OG por página; dados estruturados (`Course`, `Event`, `FAQ`) | Parcial | ❓ | Existem `title`, *canonical*, `robots` e `sitemap`; dados estruturados não verificados. |
| J-02 | Lighthouse mobile: LCP, INP, CLS, acessibilidade, SEO | — | ⬜ | Lighthouse não executado. |
| J-03 | URLs amigáveis, canonical, hreflang, paginação | — | ✅ | *Canonical* aponta para o domínio do fornecedor — `juntosnaescola.com.br` **não** é o canônico. |

### Bloco K — Conformidade

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| K-01 | Termos de Uso (versão, data, foro) | Sim | 🟡 | Link “Termos de adesão” no rodapé; **texto não lido**. |
| K-02 | Política de Privacidade (controlador, DPO/encarregado, bases legais, retenção, transferência internacional) | LGPD | 🟡 | “Plataforma certificada · LGPD compliant” (alegação); **política de privacidade não localizada** no rodapé capturado. |
| K-03 | Banner de cookies e categorias | Sim | ⬜ | Não observado. |
| K-04 | Tratamento de dados de menores | ECA Digital/LGPD art. 14 | ⬜ | Não observado. |
| K-05 | Política de reembolso e cancelamento | CDC | ⬜ | Não observado. |
| K-06 | Declaração de acessibilidade | LBI art. 63 | ⬜ | Não observado. |

### Bloco L — UX e identidade visual (apenas observação funcional; não copiar)

| ID | Item | Esperado | Observado | Nota / evidência |
|---|---|---|---|---|
| L-01 | Paleta, tipografia e sistema de componentes | — | ✅ | Tema escuro com acentos azul e âmbar, tipografia sem serifa. Apenas observação funcional — **nada foi copiado**. |
| L-02 | Responsividade e uso móvel | Sim | ⬜ | Somente viewport de desktop capturado. |
| L-03 | Acessibilidade rápida: contraste, foco de teclado, texto alternativo, legendas | WCAG 2.2 AA | ⬜ | Não avaliado. |
| L-04 | Estados vazios, mensagens de erro, microcopy | — | ✅ | Estado de erro observado: “Não foi possível carregar as categorias” com “Tentar novamente” (efeito do backend bloqueado no ambiente). |

## 8. Como completar a análise

O domínio entrega o aplicativo do fornecedor; para ver o **tenant** é preciso saber **onde está a vitrine**. Escolha uma ou combine:

| Opção | O que fazer | Esforço |
|---|---|---|
| **A — Informar a vitrine real** (recomendada) | Enviar a **URL pública** da vitrine/curso do *Juntos na Escola* (pode ser outro domínio, subdomínio ou um link `/m/<curso>` ou `/loja`). Depois, pedir “complete o Doc 02 com essa URL” | 2 min |
| **B — Enviar material** | *Prints* de tela cheia (home, catálogo, página de curso, checkout, área do aluno, certificado), PDF e/ou vídeo curto. Guardar fora do repositório ou em `docs/apex-cursos-livres/evidencias/` apenas se houver direito de uso | 15–30 min |
| **C — Colar texto** | Menu, títulos, lista de cursos, preços e textos legais (termos, privacidade, reembolso, certificado) | 10 min |
| **D — Liberar o *host* do *backend* público do fornecedor** | Só se A–C não bastarem: permite que o catálogo e os planos carreguem na renderização. **Não recomendado antes de A–C** — pode não revelar o *tenant* e envolve um serviço de terceiro; requer nova aprovação de rede | 5 min |

> ⚠️ **Limites da análise de concorrente:** usar **apenas informação pública** ou conta própria/autorizada; **não** burlar controles de acesso; **não** copiar textos, imagens, cursos ou identidade visual (Lei 9.610/1998; concorrência desleal); **não** registrar credenciais (inclusive as de demonstração do site); registrar **data, rota e método** de cada evidência. A ApeX **se inspira em funcionalidade**, jamais **reproduz expressão**.

## 9. Ficha de achado (um por funcionalidade relevante)

```text
ID do achado:        JNE-0001
Bloco/Item:          (ex.: F-05)
Descrição neutra:    (o que o site faz, em linguagem própria — sem copiar texto)
Evidência:           (rota + data/hora + método; arquivo bruto fora do repositório)
Pontos fortes:
Pontos fracos / lacunas:
Requisito ApeX relacionado: (ex.: RF-LMS-014)
Decisão:             [ ] Adotar  [ ] Superar  [ ] Evitar  [ ] Fora de escopo
Justificativa:
```

## 10. Critérios de conclusão (Definition of Done da análise)

- [x] Acesso ao domínio e levantamento somente leitura, sem login e sem credenciais (15/12/2026).
- [x] Checklist A–L revisto: cada item tem status e nota (§7).
- [x] Matriz de rastreabilidade preenchida (§5) — **falta revisão do PM**.
- [ ] **Vitrine do tenant observada**, com ≥ 3 fluxos: (1) descoberta → cadastro, (2) catálogo → compra, (3) aula → avaliação → certificado (§8).
- [ ] Textos legais do tenant (termos, privacidade, reembolso, claims de certificado) lidos e comparados com o Doc 16.
- [x] Decisão do patrocinador sobre os **candidatos a RF** (§5, linhas 5, 6, 7, 9 e 18) e sobre **Q-01** — comunicada em 30/12/2026 (a fase de cada RF de Q-07 foi **proposta pela equipe de especificação** e **confirmada pelo patrocinador em 01/01/2027**; a ata, B-15, está em rascunho).
- [ ] **Endereço da vitrine real do Juntos na Escola** (continua em aberto; B-01).

> Evidências brutas (HTML, JS, CSS e capturas) **não** foram adicionadas ao repositório: são conteúdo de terceiros. Este documento registra data, rota e método.

## 11. Documentos revistos com este levantamento

| Documento | O que mudou |
|---|---|
| [00 Resumo](00-resumo-executivo.md) e [README](README.md) | Status do site: de “não analisado” para “parcialmente analisado”; limites e próximos passos |
| [01 Benchmark](01-pesquisa-benchmark.md) | Nova §2.12 (perfil e lições); §0 e §5 atualizados |
| [04 PRD](04-prd.md) | Q-01, Q-07 e R-12 atualizados; **v1.2 (30/12/2026): decisões Q-01…Q-09 registradas em §10, EP-17/EP-18, riscos R-13…R-15** |
| [16 Jurídico](16-juridico-compliance.md) | §9.3: alegações observadas que a ApeX não reproduz |
| [19 Roadmap](19-roadmap-backlog-equipe.md) | B-01 redefinida: faltam a vitrine do tenant e a decisão sobre candidatos a RF |
| [05 RF](05-requisitos-funcionais.md), [07 Formatos](07-catalogo-formatos-produto.md), [14 UX](14-ux-jornadas-telas.md) | **v1.2 (30/12/2026)**: os candidatos decididos viraram RF (Doc 05: 357 → **370**); a vitrine real continua pendente |

## 12. Impacto no cronograma

A análise parcial **não bloqueia** a Fase 0/1. O risco **R-12** (aderência ao site de referência) **diminui, mas não fecha**: sabemos que o domínio serve um SaaS white-label, **não** o que o tenant vende, para quem e a que preço. Se a vitrine mostrar um modelo específico (p. ex., B2G com escolas/redes públicas), ele **não está contemplado** nos documentos atuais e entraria como épico adicional.
