# Como medir o efeito de uma skill

Este é um protocolo proposto, não um resultado de benchmark.

1. Fixe commit, modelo, instrução, acesso, tempo e orçamento. Rode A sem skill e B com uma única skill em sessões limpas. Se possível, alterne a ordem e repita com tarefas diferentes.
2. Compare saídas às cegas pela mesma régua: invariantes respeitadas, dependências corretas, testes que detectam regressão, retrabalho, latência e tokens, se medidos.
3. Registre condições, falhas e casos que não diferenciaram A e B. Um exemplo aprovado não é evidência de ganho generalizado.
4. Use casos novos para confirmar melhorias antes de adicionar restrições permanentes às skills.
