---
name: revisao-de-arquitetura
description: Revise código e decisões existentes procurando dependências invertidas, regras de negócio vazando para integrações e fronteiras de consistência mal definidas. Entregue achados comprováveis.
---

# Revisão de arquitetura

1. Leia o problema e a decisão vigente. Trace um caminho real desde a entrada até o efeito final. Não julgue apenas nomes de pastas.
2. Inspecione dependências, formatos que atravessam fronteiras, composição de adaptadores e testes. Registre arquivo e linha. Diferencie acoplamento de infraestrutura de uma biblioteca puramente computacional.
3. Compare as invariantes declaradas com as transações e os caminhos de falha. Avalie o custo de refatorar contra o custo do problema observável, não contra um desenho idealizado.
4. Em integrações de IA, verifique quem valida a decisão, o que ocorre sem evidência e se substituir o fornecedor exige mudar políticas. Uma instrução no prompt não substitui controle executável.
5. Por achado, descreva evidência, impacto, menor correção útil e teste de regressão. Separe verificado, hipótese e não testado. Não altere o código se a tarefa for somente revisão.

**Saída:** veredito, achados ordenados por impacto, cobertura dos testes e limites da revisão.
