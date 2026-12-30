# Modelo financeiro ilustrativo da ApeX

Simulador de 24 meses usado no [Doc 17](../17-negocio-financeiro.md).

> **v1.2 (30/12/2026):** os cenários abaixo são o plano B2C de *operação própria* da v1.0 e **deixaram de ser o plano de negócio** (a ApeX licencia software white-label a empresas e criadores; Doc 04 Q-01 e Q-03). Ficam como **teste de estresse da venda de cursos** (agora o negócio dos clientes criadores) e referência de custo de construção. O prazo (`BUILD_MONTHS` etc.) deriva do backlog reestimado e `scripts/render_doc17.py` **falha** se as constantes divergirem dele. A **grade de equilíbrio da licença e da comissão** e o orçamento ilustrativo da Fase 0 são gerados por `scripts/render_doc17.py` (Doc 17 §1.1).

> **Todas as premissas são ilustrativas** e devem ser substituídas por dados reais (cotações de PSP, fornecedores, salários) e por resultados dos testes da Fase 0. O modelo é um **teste de estresse da estrutura de negócio**, não uma previsão.

```bash
python3 model.py                # imprime as tabelas em Markdown e grava cenario_*.csv
python3 model.py --out ./saida  # escolhe o diretório de saída
```

- Cenários: `conservador`, `base`, `otimista` e `alvo (enxuto)` ("o que precisa ser verdade").
- O script verifica invariantes a cada execução (acumulado = soma corrente, identidade da contribuição, sem receita antes do lançamento, valores finitos).
- Colunas dos CSV (por mês): leads, novos clientes, pedidos, receita bruta, reembolsos e *chargebacks*, receita líquida, impostos, PSP, repasse a instrutores, afiliados, infraestrutura variável, suporte, contribuição, marketing, equipe, outros fixos, resultado operacional, acumulado, base de assinantes, base B2B e alunos ativos.
- Não inclui: receita de licença e comissão da plataforma (só a grade estática do Doc 17 §1.1), *take rate* de marketplace aberto, API, certificações, sazonalidade, fluxo de caixa financeiro, custo de produção de conteúdo (ver Doc 17 §3 e §8).
