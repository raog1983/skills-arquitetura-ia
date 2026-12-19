---
name: arquitetura-limpa
description: Desenhe ou refatore fronteiras entre regras de negócio, casos de uso, bancos, interfaces e provedores de IA. Use quando independência tecnológica ou testes isolados forem relevantes.
---

# Arquitetura Limpa

1. Identifique o caso de uso, as regras que ele precisa preservar e o que é detalhe substituível.
2. Desenhe dependências de código apontando para as políticas mais estáveis. Se o caso de uso precisar de persistência ou IA, defina um contrato com vocabulário da aplicação, sem devolver o tipo do SDK.
3. Ponha tradução de dados, SDKs e detalhes operacionais nos adaptadores. Ligue implementações concretas no ponto de composição. O núcleo não deve depender do fornecedor.
4. Para IA, mantenha permissões, destino e validação do resultado em código. Saída gerada é proposta; ausência de evidência e falha do provedor são estados explícitos.
5. Demonstre uma regra isolada, um contrato do adaptador e, se houver integração real, um teste do caminho de uso. Evite criar portas para abstrações que não protegem uma fronteira real.

**Saída:** diagrama breve, regra por camada, dependências permitidas e teste verificável. Não introduza microserviços apenas para refletir a estrutura de pastas.
