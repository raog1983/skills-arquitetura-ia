---
name: ddd-tatico
description: Modele entidades, objetos de valor e agregados quando o negócio exige identidade, invariantes e regras de consistência. Use exemplos do domínio, não padrões por obrigação.
---

# DDD tático

1. Liste comandos, estados e exemplos válidos, inválidos e de borda.
2. Use identidade onde o negócio precisa reconhecer a mesma coisa enquanto seus atributos mudam. Use objeto de valor, preferencialmente imutável, para conceitos definidos por seus atributos.
3. Delimite um agregado pelas invariantes que precisam permanecer consistentes na mesma transação. Ele pode conter mais de uma entidade. Justifique tanto separações quanto agrupamentos.
4. Entre agregados, prefira referências por identidade quando não houver necessidade de gravá-los como uma unidade. Use eventos e consistência eventual só onde o negócio tolerar atraso; trate reprocessamento e ordem de entrega quando relevantes.
5. Teste o caso aceito e a tentativa de quebrar cada invariante. Se ela vale sob concorrência, um teste em memória não prova que o banco a preserva.

**Saída:** responsabilidades, invariantes, fronteiras transacionais, exemplos e testes. Não introduza CQRS ou Event Sourcing sem uma necessidade demonstrada.
