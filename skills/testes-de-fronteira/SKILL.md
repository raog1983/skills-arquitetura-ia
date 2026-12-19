---
name: testes-de-fronteira
description: Desenhe testes de regras, contratos de adaptadores e fluxos completos para comprovar separação arquitetural e comportamento em falhas relevantes.
---

# Testes de fronteira

- Regra: teste a invariante em memória com contraexemplos. Verifique efeitos, não apenas retornos.
- Contrato: aplique os mesmos cenários a cada implementação que se declara substituível. Não confunda ter a mesma assinatura com cumprir a mesma semântica.
- Integração: quando houver destino real, valide no ambiente permitido o que foi persistido, não só a resposta do adaptador.
- Se houver efeitos externos, escolha cenários relevantes: ausência de dado, repetição, falha depois de gravar e retomada. Não transforme os quatro em lista obrigatória para alterações sem esse risco.
- Registre o ambiente, o comando, a evidência, as integrações não testadas e o custo operacional. Um fake não comprova concorrência, permissões ou comportamento do fornecedor.

**Saída:** matriz regra → teste → evidência → limite restante.
