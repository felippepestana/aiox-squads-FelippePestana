# 17 — Plano de Negócio e Modelo Financeiro

> **ApeX Plataforma de Cursos Livres** · Documento 17 · v1.2 · 30/12/2026 (v1.0: 21/10/2026) · Status: **Teste de estresse e orçamento da Fase 0, reestimados pelas decisões de 28–30/12/2026 (não é previsão)**
> Código: [`modelo-financeiro/model.py`](modelo-financeiro/model.py) · Dados: [`cenario_*.csv`](modelo-financeiro/) · Receitas: [Doc 03](03-visao-produto-estrategia.md) §3

> ⚠️ **Leia antes de usar qualquer número.** **Todas as premissas deste documento são hipóteses ilustrativas** — nenhuma vem de dados reais da ApeX, e **preços de fornecedores, taxas de PSP, salários, CPL e conversões não foram cotados nem medidos**. O modelo serve para (1) explicitar a estrutura do negócio, (2) mostrar quais alavancas importam e (3) dizer **o que precisa ser verdade** para a conta fechar. **Não é um orçamento nem uma projeção.** As únicas referências de mercado usadas são as taxas dos marketplaces publicadas por fontes de terceiros (§2.2), de confiabilidade limitada.

> 🔄 **O que mudou em 30/12/2026 (Doc 04 §10).** (1) O negócio da ApeX passa a ser **licenciar a plataforma white-label** a **empresas e criadores** (Q-01, Q-03), com **comissão** talvez para criadores (Q-10; depende do parecer do contador, Q-04). (2) **Orçamento só para a Fase 0** de 6 semanas (Q-05); o resto depende do portão G0. (3) Núcleo com **6 engenheiros**, **comprando** login único, checkout com *split* e suporte (Q-09; **nenhum fornecedor escolhido**). (4) Por isso os **quatro cenários** deste documento (conservador, base, otimista, alvo) — o plano B2C de **operação própria** da v1.0 — **deixam de ser o plano de negócio** e ficam como **teste de estresse da venda de cursos (agora o negócio dos clientes criadores)** e referência de custo de construção. (5) O novo §1.1 traz o **orçamento ilustrativo da Fase 0** e o **equilíbrio da licença e da comissão**. **Nada disso foi validado com clientes**: é a tarefa do G0.

## 1. Conclusões (sob as premissas ilustrativas)

> Esta seção é **gerada** por `scripts/render_doc17.py` a partir do modelo e do backlog; não editar os números à mão.

<!-- CONCLUSIONS:START -->
1. **Nenhum cenário atinge o equilíbrio em 24 meses**, nem o otimista. A necessidade máxima de caixa fica entre **R$ 5,4 a 5,9 mi** nos três cenários genéricos e em **R$ 3,7 mi** no cenário-alvo.
2. **A equipe é o custo dominante:** R$ 4,5 mi dos R$ 5,4 a 5,9 mi (8 a 14 pessoas a R$ 18 mil/mês cada, incluindo a **construção** da plataforma). A **sensibilidade confirma**: ±20% no custo por pessoa move o caixa de pico em R$ 0,9 mi; nenhuma outra alavanca chega perto.
3. **O escopo da Fase 1 não cabe em 17 semanas com a equipe prevista.** O backlog tem 81 histórias e **771 pessoas-dia** (629 só no núcleo da primeira venda). Com 6 engenheiros (fator de foco de 65%) isso leva **~40 semanas** (~32 para o núcleo); fechar em 17 semanas exigiria **~14 engenheiros**. Por isso **a primeira venda ocorre no mês 10** (não no mês 5 ou 6; a v1.0 previa o mês 8) e **cada 3 meses de atraso adicionam R$ 0,4 mi à necessidade de caixa**.
4. **Curso de ticket baixo vendido a tráfego pago frio não paga o próprio CAC.** No cenário base, o CAC do canal pago é **R$ 333** e a contribuição da 1ª compra é **R$ 80** (LTV de 12 meses: R$ 101; **LTV/CAC = 0,3**). Para a 1ª compra se pagar seria preciso **ticket ≥ R$ 647** ou **conversão lead→compra de 12,5%**.
5. **Mídia paga adicional piora o resultado** enquanto a economia unitária for negativa (no base, +20% de orçamento de mídia custa R$ 10 mil/mês no mês 24). **Escalar tráfego só faz sentido depois de provar CAC ≤ contribuição.**
6. **O cenário-alvo ("o que precisa ser verdade") chega mais perto, mas ainda não empata no mês 24:** a equipe fica nas 8 pessoas que constroem a Fase 1 (sem crescer para 14), ticket de **R$ 297** com *bump* e trilhas, aquisição puxada por **orgânico, webinars e afiliados** (1.500 leads orgânicos/mês, +8% a.m.), conversão de **4,5%**, **ApeX Pass** com 8% de adesão e 5% de churn, 2 novos contratos B2B/mês e IA resolvendo 70% dos tickets. Ainda faltam **R$ 100 mil/mês** no mês 24 (a contribuição teria de crescer **1,9×**).
7. **Escala exigida para empatar:** entre **R$ 264 mil e R$ 968 mil de receita bruta mensal**, conforme o tamanho da equipe (4 a 14 pessoas) e a parcela de mídia (§5.3).
8. **Estes cenários não representam a receita nova da plataforma.** Desde as decisões de 28–30/12/2026 a ApeX **licencia software white-label** a empresas e criadores (Q-01, Q-03) e, para criadores, talvez cobre **comissão** (Q-10, Q-04); isso depende de **H-07 e H-08, ainda sem dado**. O §1.1 mostra o que precisaria ser verdade. **Os cenários continuam úteis** porque vender curso de ticket baixo é agora o negócio dos **clientes criadores**: se o CAC deles não fecha (conclusões 4 e 5), eles não pagarão licença nem comissão.
<!-- CONCLUSIONS:END -->

> **Implicação prática:** não comprometer a equipe completa antes de **validar H-07 e H-08** (empresas e criadores pagam) e as demais hipóteses (Doc 03 §9). Financiar por **estágios com critérios de passagem** (§6) — hoje **só a Fase 0 tem orçamento**.

### 1.1 Orçamento da Fase 0 e equilíbrio da licença e da comissão (decisões de 28–30/12/2026)

> Esta seção é **gerada** por `scripts/render_doc17.py` com as premissas de custo de `modelo-financeiro/model.py`; não editar os números à mão.

<!-- DECISIONS:START -->
> **Tudo abaixo é ilustrativo.** Usa as premissas de custo do modelo (R$ 18 mil por pessoa, R$ 20 mil de ferramentas e R$ 12 mil de jurídico/contábil por mês), **sem cotações de fornecedores**. Os pontos de grade (receita média por *tenant*, *take rate*) **não são preços propostos**; o preço e o modelo de cobrança (licença × comissão) são a questão **Q-10**, e o regime tributário (Q-04) ainda depende de parecer do contador — os valores são **antes de impostos**.

**Orçamento da Fase 0 (aprovado em princípio, Q-05; equipe de 4 e valor de referência confirmados em 01/01/2027; valor final a fixar em B-13).** 6 semanas (~1,4 mês) com 4 pessoas: **≈ R$ 144 mil** (pessoas R$ 99 mil; ferramentas e jurídico R$ 44 mil). **Não inclui** pareceres externos (B-03, B-10, B-17), pesquisa, INPI nem fornecedores — nada disso foi cotado.

**O que o G0 destrava (ainda não aprovado).** Equipe de 8 pessoas (6 engenheiros): **R$ 176 mil por mês**. Até a primeira venda (núcleo de ~32 semanas): **≈ R$ 1,3 mi**; Fase 1 completa (~40 semanas): **≈ R$ 1,6 mi**. **Cada mês de atraso custa ≈ R$ 176 mil sem receita.**

**Equilíbrio da licença de software.** Número mínimo de *tenants* pagantes para cobrir o custo fixo mensal, por receita média mensal por *tenant* (ARPA). Cada célula mostra o mínimo com **margem de contribuição de 100%** e, entre parênteses, com **margem de 70%** (hipótese de custo variável de vídeo, IA e e-mail por *tenant*):

| Equipe | Custo fixo/mês | ARPA R$ 500 | ARPA R$ 1.500 | ARPA R$ 3.000 | ARPA R$ 6.000 |
|---|---:|---:|---:|---:|---:|
| 8 pessoas | R$ 176 mil | 352 (503) | 118 (168) | 59 (84) | 30 (42) |
| 10 pessoas | R$ 212 mil | 424 (606) | 142 (202) | 71 (101) | 36 (51) |
| 14 pessoas | R$ 284 mil | 568 (812) | 190 (271) | 95 (136) | 48 (68) |

**Equilíbrio da comissão sobre as vendas dos criadores.** Vendas brutas mensais dos *tenants* criadores necessárias para cobrir o custo fixo, por *take rate* líquido (hipótese; vendas contadas ao ticket de R$ 297 do cenário-alvo; a referência de mercado do §2.2 é de ~5% a 10% mais fixo, **antes** dos custos de pagamento):

| Equipe | Custo fixo/mês | 3% | 5% | 8% |
|---|---:|---:|---:|---:|
| 8 pessoas | R$ 176 mil | R$ 5,9 mi (~19,8 mil vendas) | R$ 3,5 mi (~11,9 mil vendas) | R$ 2,2 mi (~7,4 mil vendas) |
| 14 pessoas | R$ 284 mil | R$ 9,5 mi (~31,9 mil vendas) | R$ 5,7 mi (~19,1 mil vendas) | R$ 3,5 mi (~12,0 mil vendas) |

> **Leitura:** as grades **não dizem que alguém pagará esses valores**: dizem o que **precisaria ser verdade** (H-07, H-08). Se os primeiros clientes aceitarem pagar só uma fração disso, o plano precisa de uma equipe menor, de um preço maior ou de mais tempo de caixa — e é isso que o **G0** deve revelar **antes** de contratar o núcleo.
<!-- DECISIONS:END -->

## 2. Modelo de receita

### 2.1 Fontes (Doc 03 §3.2) e como entram no modelo

| # | Fonte | Fase | No modelo? | Observação |
|---|---|---|---|---|
| R1 | Venda direta (cursos, e-books, workshops, mentorias) + *order bump* e *upsell* — **agora a receita dos clientes criadores**; para a ApeX vira **comissão** (Q-10) | 1 | ✅ (como teste de estresse dos clientes) / grade do §1.1 (comissão) | Ticket, *bump*, *upsell*, recompra, reembolso, *chargeback* |
| R2 | **ApeX Pass** (assinatura) | 2 | ✅ | A partir da Fase 2: adesão sobre novos clientes e *churn* mensal |
| R3 | **B2B** (licenças) | 3 | ✅ | A partir da Fase 3: novos contratos/mês e MRR por contrato |
| R4 | Certificações/exames | 3 | ❌ | Sem dado para estimar |
| R5 | Créditos de IA | 2–3 | ❌ | Tratado como custo, não como receita |
| R6 | **Marketplace aberto** (take rate sobre terceiros) | 4 | ❌ | Alavanca de escala fora do modelo |
| R7 | **Licença de software (white-label/SaaS)** para empresas e criadores | **1** | **Grade do §1.1 (estática)** | **A receita principal da ApeX desde a Fase 1** (Q-01); preço em aberto (Q-10) |
| R8 | Patrocínio/anúncios | 4 | ❌ | |

### 2.2 Referência de mercado para *take rate* (comissão dos criadores e marketplace)

Taxas publicadas por **fontes de terceiros** (blogs de comparação/afiliados; **confirmar nas páginas oficiais**):

| Plataforma | Taxa padrão no cartão (venda direta) |
|---|---|
| Hotmart | 9,9% + valor fixo (R$ 2,49 ou R$ 1,00; fontes divergem) |
| Kiwify | 8,99% + R$ 2,49 |
| Eduzz | 4,9% + R$ 2,49 (8,9% + R$ 2,49 via afiliado) |
| Cakto | 4,99% + R$ 2,49; **Pix 0% + R$ 2,49** |
| Greenn | 4,99% + R$ 1,00 (*low ticket*) |

*Leitura:* o mercado cobra **cerca de 5% a 10% mais fixo** por venda. Um *take rate* da ApeX na Fase 4 deveria ser calibrado contra essa faixa **e** contra o que a ApeX entrega a mais (LMS, ao vivo, IA, operação fiscal). **O modelo de cenários não tem *take rate*; a grade do §1.1 usa pontos de grade, não propostas.**

### 2.3 Hipóteses de preço (a testar)

| Produto | Faixa de partida a testar | Racional |
|---|---|---|
| Produto de entrada (e-book, mini-curso, workshop) | R$ 29–97 | Qualificar compradores; **não** pagar CAC sozinho (§1.3) |
| Curso principal | R$ 147–297 | Ticket do modelo: 147 (base) e 297 (alvo, com trilhas) |
| Trilha/programa | R$ 397–997 | Maior contribuição por cliente; exige prova de resultado e certificação |
| ApeX Pass | R$ 39,90/mês (anual com desconto) | Receita recorrente; retenção é a variável crítica |
| B2B | R$ 2.500/mês por contrato (exemplo) | Depende do número de assentos |
| *Order bump* | R$ 19–39 | Aumenta o ticket médio com baixo atrito |

## 3. Estrutura de custos

| Categoria | Como é tratada no modelo | Observação |
|---|---|---|
| **Equipe** (inclui construção da plataforma) | Pessoas × custo mensal carregado (R$ 18 mil, ilustrativo); **Fase 0 com 4 (confirmada em 01/01/2027)**; 8→14 (genéricos) ou 5→8 (alvo) | **Custo dominante**; **só a Fase 0 está orçada** (Q-05) |
| **Mídia paga** | Orçamento mensal com crescimento e teto; CPL | Pode ser desligada até provar a economia unitária |
| **Impostos** | % da receita líquida (placeholder de 6%) | **Depende do regime e do enquadramento — definir com o contador (Q-04)** |
| **PSP** | 4,5% + R$ 1,50 por transação (placeholder) | Referência de mercado: 4,9–9,9% + R$ 1–2,49; **cotar** |
| **Repasse a instrutores** | 30% da receita líquida após taxas (25% no alvo) | Mistura de conteúdo próprio e de terceiros |
| **Afiliados** | 20% das vendas × 30% de comissão (a partir da Fase 2) | Só pago após garantia (7 dias) |
| **Infraestrutura variável** | R$ 4,50 por aluno ativo/mês (vídeo + IA + ao vivo) | **Orçamento de IA por aluno é KPI (Doc 08 §11)** |
| **Suporte** | Tickets por aluno ativo × custo por ticket humano × (1 − resolução por IA) | IA resolve 30% antes da Fase 3 e 45–70% depois |
| **Ferramentas e SaaS** | R$ 20 mil/mês | Cotar |
| **Componentes comprados (Q-09)** | **Não modelados:** login único (por usuário ativo ou por *tenant*), pagamento com *split* (taxa do provedor e KYC das subcontas) e *helpdesk* (por agente) | **Nenhum fornecedor escolhido**; a economia de esforço assumida no backlog (−30 pessoas-dia) tem **custo recorrente** que precisa ser cotado (B-09) |
| **Infraestrutura white-label por *tenant*** | Domínios, certificados, e-mails com remetente próprio, armazenamento e vídeo por *tenant* | **Não modelado**; entra na margem de contribuição da licença (§1.1) |
| **Jurídico, contábil e compliance** | R$ 12 mil/mês | DPO terceirizado, contador, advogado |

**Não modelados (levantar na Fase 0):** pareceres (ECA Digital B-03, fiscal B-10, contratos B-17), produção de conteúdo (estúdio, edição, direitos), registro de marca e busca no INPI (**ApeX, marca única**), *pentest* e auditoria de acessibilidade, seguros, recrutamento, equipamentos, contingência, custo de capital e variação sazonal.

## 4. Premissas por cenário

Os quatro cenários diferem **apenas** pelas premissas abaixo; o resto da estrutura é idêntico (ver `model.py`).

<!-- TIMELINE:START -->
A linha do tempo do modelo **deriva do backlog** (Doc 19): Fase 0 de 6 semanas + Fase 1 de ~40 semanas com 6 engenheiros (núcleo de ~32). A venda começa no **mês 10** (após o núcleo da Fase 1); os recursos da Fase 2 (funis perpétuos, recuperação, afiliados, ApeX Pass) entram no **mês 12** e os da Fase 3 (agentes, B2B) no **mês 18**. Equipe por fase (8 a 14 pessoas nos cenários genéricos; **8 fixas** no cenário-alvo): fases 0–1 até o mês 11, fase 2 até o mês 15, fase 3 até o mês 18, fase 4 depois.
<!-- TIMELINE:END -->

- **conservador / base / otimista:** mesma equipe (8→14); variam CPL, conversão, ticket, reembolso, adesão e *churn* do Pass, crescimento orgânico e resolução por IA.
- **alvo (enxuto):** **não é uma previsão.** É o conjunto de condições que o plano **precisa provar** para se aproximar do equilíbrio: equipe que **não cresce** além das 8 pessoas da Fase 1, ticket maior com trilhas, aquisição puxada por orgânico, webinars e afiliados, mais B2B e Pass.

<!-- MODEL:START -->
## 5. Resultados

> Gerados por `model.py` (verificações de consistência: **OK** nos quatro cenários). Valores em R$ nominais, sem inflação.

### 5.1 Resumo por cenário

| Indicador | conservador | base | otimista | alvo (enxuto) |
|---|---:|---:|---:|---:|
| Receita bruta no mês 12 | R$ 6.487 | R$ 17.521 | R$ 40.411 | R$ 67.659 |
| Receita bruta no mês 24 | R$ 21.406 | R$ 59.115 | R$ 142.797 | R$ 212.528 |
| Resultado operacional no mês 12 | -R$ 242.896 | -R$ 237.693 | -R$ 226.422 | -R$ 162.407 |
| Resultado operacional no mês 24 | -R$ 341.314 | -R$ 322.895 | -R$ 280.497 | -R$ 100.125 |
| Margem de contribuição no mês 24 | 52% | 51% | 52% | 57% |
| Mês de equilíbrio (sustentado) | não atinge em 24 meses | não atinge em 24 meses | não atinge em 24 meses | não atinge em 24 meses |
| Necessidade máxima de caixa (pico do déficit acumulado) | R$ 5.853.254 | R$ 5.710.104 | R$ 5.385.524 | R$ 3.711.806 |
| Resultado acumulado em 24 meses | -R$ 5.853.254 | -R$ 5.710.104 | -R$ 5.385.524 | -R$ 3.711.806 |
| Custo de equipe acumulado em 24 meses | R$ 4.464.000 | R$ 4.464.000 | R$ 4.464.000 | R$ 3.456.000 |
| Quantas vezes a contribuição do mês 24 precisaria crescer para empatar | 33,5x | 12,2x | 4,9x | 1,9x |
| Clientes adquiridos em 24 meses | 925 | 2.302 | 4.824 | 4.587 |

### 5.2 Economia unitária

| Indicador | conservador | base | otimista | alvo (enxuto) |
|---|---:|---:|---:|---:|
| Contribuição da 1ª compra (após reembolsos, taxas, repasse, afiliados) | R$ 68 | R$ 80 | R$ 92 | R$ 172 |
| CAC do canal pago (CPL ÷ conversão) | R$ 900 | R$ 333 | R$ 154 | R$ 167 |
| LTV em 12 meses (contribuição) | R$ 77 | R$ 101 | R$ 128 | R$ 229 |
| LTV/CAC (canal pago) | 0,1 | 0,3 | 0,8 | 1,4 |
| Payback na 1ª compra (meses; >1 = não paga na 1ª compra) | 13,3 | 4,2 | 1,7 | 1,0 |
| CAC misto no mês 24 (mídia ÷ novos clientes) | R$ 775 | R$ 292 | R$ 135 | R$ 83 |
| Preço mínimo do produto para a 1ª compra pagar o CAC pago | R$ 1.809 | R$ 647 | R$ 286 | R$ 286 |
| Conversão lead→compra necessária para a 1ª compra pagar o CAC pago | 26,6% | 12,5% | 7,5% | 4,3% |

> **Leitura:** a 1ª compra de um produto de ticket baixo **não paga** o CAC do tráfego pago nos cenários genéricos; só o cenário-alvo (ticket e conversão maiores, CPL menor) chega perto de pagá-lo na 1ª compra.

### 5.3 Ponto de equilíbrio estático

Fórmula: receita bruta necessária = custos fixos ÷ (margem de contribuição sobre a receita bruta − mídia como % da receita bruta).
Custos fixos = equipe × custo por pessoa + ferramentas + jurídico/contábil. Margem de contribuição observada no mês 24 de cada cenário.

| Equipe | Custos fixos/mês | Receita bruta necessária (margem do base, mídia 15%) | idem (margem do alvo, mídia 15%) | idem (margem do alvo, mídia 25%) | Primeiras compras/mês equivalentes (ticket do alvo) |
|---:|---:|---:|---:|---:|---:|
| 4 | R$ 104.000 | R$ 306.409 | R$ 264.405 | R$ 354.543 | 841 |
| 6 | R$ 140.000 | R$ 412.474 | R$ 355.930 | R$ 477.269 | 1.132 |
| 8 | R$ 176.000 | R$ 518.538 | R$ 447.455 | R$ 599.996 | 1.423 |
| 12 | R$ 248.000 | R$ 730.667 | R$ 630.505 | R$ 845.449 | 2.005 |
| 14 | R$ 284.000 | R$ 836.732 | R$ 722.030 | R$ 968.175 | 2.296 |

(Margem de contribuição sobre receita bruta no mês 24: base 49%, alvo 54%.)

### 5.4 Sensibilidade

| Alavanca | Resultado m24 com −20% | Resultado m24 com +20% | Caixa de pico com −20% | Caixa de pico com +20% |
|---|---:|---:|---:|---:|
| Custo por pessoa da equipe | +50.400 | -50.400 | -892.800 | +892.800 |
| Atraso de 3 meses em todo o cronograma (+3 meses de equipe antes de vender) | +3.343 | +0 | -437.009 | +0 |
| Orçamento de mídia (início) | +10.343 | -10.343 | -108.802 | +108.802 |
| CPL (custo por lead) | +4.028 | -2.686 | -38.567 | +25.711 |
| Ticket médio do produto | -3.771 | +3.771 | +36.635 | -36.635 |
| Conversão lead→compra | -3.676 | +3.676 | +35.425 | -35.425 |
| Repasse a instrutores | +3.249 | -3.249 | -25.410 | +25.410 |
| Leads orgânicos (início) | -454 | +454 | +4.571 | -4.571 |
| Taxa de reembolso | +309 | -309 | -2.974 | +2.974 |
| Churn do ApeX Pass | +83 | -75 | -395 | +369 |

(Valores são diferenças em R$ em relação ao cenário base. Na linha de atraso há só um cenário (+3 meses); a coluna de −20% mostra a diferença e a de +20% fica em zero.)

> **Leitura:** o **custo por pessoa** domina e o **atraso do cronograma** custa caro (cada mês a mais é um mês de equipe sem receita). **Mais orçamento de mídia reduz o resultado** (sinal negativo): enquanto a contribuição da 1ª compra for menor que o CAC, escalar tráfego aprofunda o déficit. **Reembolso e *churn* do Pass quase não mudam o resultado** nestas escalas, porque a base de assinantes ainda é pequena.

### 5.5 Premissas por cenário

| Premissa | conservador | base | otimista | alvo (enxuto) |
|---|---:|---:|---:|---:|
| Equipe (pessoas, fases 1/2/3/4) | 8/10/12/14 | 8/10/12/14 | 8/10/12/14 | 8/8/8/8 |
| CPL (R$/lead pago) | 18 | 12 | 9 | 9 |
| Conversão lead→compra | 2,0% | 3,0% | 4,5% | 4,5% |
| Ticket do produto principal (R$) | 127 | 147 | 167 | 297 |
| Leads orgânicos no início / crescimento mensal | 400 / 3% | 400 / 5% | 400 / 7% | 1.500 / 8% |
| Reembolso (7 dias) | 8% | 6% | 4% | 6% |
| Adesão ao ApeX Pass / churn mensal | 2% / 10% | 4% / 7% | 6% / 5% | 8% / 5% |
| Repasse a instrutores | 30% | 30% | 30% | 25% |
| Resolução de tickets por IA (a partir do mês 18) | 45% | 60% | 70% | 70% |

### 5.6 Cenário base: meses selecionados

| Mês | Leads | Novos clientes | Receita bruta | Contribuição | Marketing | Equipe + fixos | Resultado | Acumulado |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 0 | 0 | R$ 0 | R$ 0 | R$ 0 | R$ 176.000 | -R$ 176.000 | -R$ 1.408.000 |
| 11 | 3.070 | 92 | R$ 14.792 | R$ 7.819 | R$ 31.800 | R$ 176.000 | -R$ 199.981 | -R$ 1.982.448 |
| 14 | 3.642 | 120 | R$ 20.270 | R$ 8.772 | R$ 37.874 | R$ 212.000 | -R$ 241.102 | -R$ 2.700.588 |
| 17 | 4.322 | 143 | R$ 24.949 | R$ 10.522 | R$ 45.109 | R$ 248.000 | -R$ 282.587 | -R$ 3.506.868 |
| 20 | 5.129 | 185 | R$ 40.334 | R$ 18.946 | R$ 53.725 | R$ 284.000 | -R$ 318.780 | -R$ 4.425.543 |
| 24 | 6.444 | 232 | R$ 59.115 | R$ 28.932 | R$ 67.827 | R$ 284.000 | -R$ 322.895 | -R$ 5.710.104 |

<!-- MODEL:END -->

## 6. O que precisa ser verdade e como validar

### 6.1 Condições

| # | Condição (cenário-alvo) | Por que importa | Como validar (Fase 0–1) | Hipótese |
|---|---|---|---|---|
| C1 | **CAC pago ≤ contribuição da 1ª compra**, ou LTV 12 m / CAC ≥ 3 | Sem isso, mais mídia piora o resultado (§1.4) | 3 funis de teste (webinar, lead magnet, quiz) com orçamento pequeno, medindo CPL, comparecimento, conversão | H-01 |
| C2 | **Ticket médio por cliente ≥ ~R$ 300** (curso + *bump* + trilha) | Preço mínimo para o canal pago se pagar é alto (§5.2) | Testes de preço e de oferta de trilha; *order bump* | H-01 |
| C3 | **Aquisição orgânica, de afiliados e de webinars** relevante (≥ 1.500 leads/mês no início) | Reduz o CAC médio | SEO, conteúdo, parcerias, afiliados-piloto | H-01 |
| C4 | **Tutor IA e Pass aumentam retenção e receita** (adesão ≥ 8%, churn ≤ 5%) | Receita recorrente é o que paga a equipe | Teste A/B do tutor; piloto de Pass com Pix Automático | H-02, H-05 |
| C5 | **Equipe que não passa de 8 pessoas** sustentada por automação e *buy-over-build* | O custo de equipe domina (§1.2) | Escopo reduzido do MVP; adotar serviços prontos (ADR-003); medir taxa de automação | — |
| C6 | **B2B** (≥ 2 contratos/mês) | Receita de maior valor por contrato | 10 entrevistas e 3 pilotos de RH | H-06 |
| C7 | **Criadores** aderem a repasse automático e **aceitam o contrato** (responsabilidade por conteúdo e venda a menores) | Sem eles a plataforma não tem catálogo nem comissão | Piloto com 5 criadores, com cobrança real | H-04, H-08 |
| C8 | **Marketplace aberto da Fase 4** com *take rate* viável | Receita sem custo de produção de conteúdo | Pesquisa com criadores; modelo próprio de *take rate* | (novo) |
| **C9** | **Empresas pagam a licença** no valor necessário (§1.1) | É a receita principal da ApeX desde a Fase 1 | Entrevistas P10 + carta de intenção, pré-venda ou piloto pago (B-16) | **H-07** |
| **C10** | **Criadores pagam** (licença e/ou comissão) o suficiente para cobrir o custo fixo | Sem isso a ApeX financia a plataforma sozinha | Piloto com 5 criadores, com cobrança real (B-16); parecer fiscal (Q-04) | **H-08** |
| **C11** | **Compras de componentes** reduzem o esforço sem custo recorrente proibitivo | O esforço de construção assume −30 pessoas-dia | Escolha dos fornecedores e cotação (B-09) | (novo) |

### 6.2 Portões de decisão por estágio (propostos)

| Portão | Quando | Pergunta | Critério de passagem (G0 definido em 01/01/2027; os demais são propostos) |
|---|---|---|---|
| **G0** | Fim da Fase 0 (6 semanas) | **Empresas e criadores pagam?** | **2 empresas e 5 criadores** aceitam pagar, com **pré-venda ou piloto pago** (carta de intenção não conta), tendo como referência uma **licença de R$ 1.500 por mês por empresa**; a **comissão de referência dos criadores foi deixada em aberto por decisão do patrocinador** e fecha com a Q-10, até o G0. **Isso mostra disposição a pagar, não que o caixa fecha:** pela grade do §1.1, a equipe de 8 só fecha com cerca de 118 *tenants* a esse valor (168 com margem de 70%); parecer B-03 e minutas B-17 em andamento; marca ApeX consultada no INPI (B-02); fornecedores a comprar escolhidos (B-09); **orçamento do núcleo aprovado só se o critério for atendido** |
| **G1** | Fim da Fase 1 (MVP) | O fluxo vende e entrega sozinho? | **RA% ≥ 90%** (receita automatizada); reembolso e NFS-e automáticos; ativação 24 h ≥ 70%; custo de IA por aluno dentro do orçamento |
| **G2** | Fim da Fase 2 | O crescimento é rentável por cliente? | **LTV/CAC ≥ 3** em ao menos um canal; Pass com churn dentro da meta; webinar/evergreen convertendo |
| **G3** | Fim da Fase 3 | A operação é enxuta? | ≥ 60% dos tickets resolvidos por IA; equipe ≤ o orçado; pilotos B2B pagantes |
| **G4** | Antes da Fase 4 | Vale abrir como **marketplace aberto**? (o white-label já existe desde a Fase 1) | Um criador externo vende sem intervenção; modelo de *take rate* validado |

## 7. Perguntas estratégicas que o plano precisa responder

1. **Qual é o papel da ApeX no ecossistema?** *Respondida em 28–30/12/2026 (Q-01):* **plataforma white-label licenciada desde a Fase 1** — marca única ApeX (Q-06). Aberta: o **modelo e o preço da cobrança** (licença × comissão; Q-10) e o **enquadramento tributário** (Q-04).
2. **Quanto capital e por quanto tempo?** *Respondida em parte (Q-05):* **orçamento só para a Fase 0**. O que o G0 destrava custa ≈ R$ 1,3 mi até a primeira venda (§1.1, ilustrativo); **o orçamento do núcleo ainda será decidido após o G0**.
3. **Qual mix de aquisição?** Dependência de mídia paga é incompatível com ticket baixo (§1.3).
4. **Quais clientes pagam e quais nichos?** *Respondida em parte (Q-03):* primeiros clientes são **empresas e criadores**; escolas ficam de fora por ora. Falta a **disposição a pagar** (H-07, H-08).
5. **Como equilibrar escopo e prazo?** Reduzir o MVP ao núcleo "vender e entregar" para antecipar receita.

## 8. Limitações e próximos passos

| Limitação | Próximo passo |
|---|---|
| Premissas não vêm de dados reais | Substituir por cotações de PSP, fornecedores e salários; medir CPL/conversão nos testes da Fase 0 |
| Os cenários modelam a **venda de cursos** (B2C), **não** a receita de licença e comissão da plataforma; o §1.1 é uma **grade estática** | Substituir por um modelo da licença/comissão (clientes por mês, ARPA, *churn*, custo variável por *tenant*) assim que a Fase 0 trouxer dados (B-16) |
| Sem *take rate* do marketplace aberto, API e certificações | Estender o modelo com receitas da Fase 4 e margens próprias |
| Retenção modelada de forma simples (*churn* único) | Modelar coortes e *churn* por produto |
| Sem sazonalidade e sem efeito de marca | Incluir calendários de lançamento e campanhas |
| Regime tributário genérico | Refazer com o regime e os CNAEs reais (Q-04) |
| Equipe e custo por pessoa uniformes; capacidade de engenharia estimada por pesos grosseiros (S/M/L); **economia por compra de componentes é hipótese** | Detalhar por função, regime (CLT/PJ) e fornecedores; reestimar com o fornecedor escolhido (B-09) |
| Sem fluxo de caixa financeiro (prazos de recebimento do PSP, antecipação, capital de giro) | Adicionar prazos de recebimento e repasse |
| Marketing como custo só de mídia | Incluir criativos, ferramentas, agências, produção |

**Como reproduzir:** `python3 docs/apex-cursos-livres/modelo-financeiro/model.py` imprime as tabelas e grava os CSV por cenário; o script **verifica invariantes** (acumulado = soma corrente; identidade da contribuição; sem receita antes do lançamento; valores finitos).
