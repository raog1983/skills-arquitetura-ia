# Skills de Arquitetura para IA

Guia prático em português para projetar, implementar e revisar software com agentes de IA. A proposta é transformar decisões de arquitetura em instruções curtas, exemplos originais e verificações reproduzíveis.

| Skill | Quando usar | Entrega |
|---|---|---|
| [arquitetura-limpa](skills/arquitetura-limpa/SKILL.md) | Separar casos de uso de banco, interface e IA | Mapa de dependências e testes de contrato |
| [ddd-estrategico](skills/ddd-estrategico/SKILL.md) | Entender o problema, a linguagem e os limites entre áreas | Glossário e mapa de contextos |
| [ddd-tatico](skills/ddd-tatico/SKILL.md) | Modelar identidade, invariantes e consistência | Modelo com exemplos e testes |
| [revisao-de-arquitetura](skills/revisao-de-arquitetura/SKILL.md) | Revisar uma decisão ou mudança já existente | Achados com evidências e próximos testes | 
| [fronteira-de-ia](skills/fronteira-de-ia/SKILL.md) | Usar sugestões de IA sem delegar permissões ou estado | Contrato verificável para a saída do modelo |
| [testes-de-fronteira](skills/testes-de-fronteira/SKILL.md) | Comprovar regras e substituição de adaptadores | Matriz de testes de regra, contrato e integração |

## Como usar

Leia primeiro a descrição das skills e escolha só as necessárias para a tarefa. Copie a pasta inteira da skill para o diretório documentado pelo seu agente. Se ele não reconhecer Agent Skills, abra o SKILL.md e forneça seu conteúdo explicitamente. Não há instalador, não há links simbólicos, e nenhum script é executado durante a instalação. Consulte a [especificação Agent Skills](https://agentskills.io/specification). Não presumimos que todos os agentes carreguem os arquivos do mesmo jeito.

Exemplo de pedido: “Use arquitetura-limpa. Separe o caso de uso de confirmar uma reserva do adaptador de calendário. Mostre as regras e um teste que prove que trocar o adaptador não muda o comportamento.”

## Exercício executável

[Reserva de salas fictícia](exemplos/reserva-de-sala/README.md), em Python 3.10+ e sem dependências externas. Da raiz:

    python -m unittest discover -s exemplos/reserva-de-sala/tests -v

A suíte verifica invariantes e mostra que o controle de importação detecta uma violação sintética. Isso testa o exemplo e a fronteira, não mede automaticamente a qualidade de um agente. Veja o [protocolo A/B](docs/protocolo-ab.md).

## Leituras dos autores

- Robert C. Martin: [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) e [regra de dependência, amostra da editora](https://www.informit.com/articles/article.aspx?p=2832399).
- Eric Evans: [Domain-Driven Design Reference](https://www.domainlanguage.com/ddd/reference/).
- Vaughn Vernon: [amostra oficial de Implementing Domain-Driven Design, sobre agregados](https://ptgmedia.pearsoncmg.com/images/9780321834577/samplepages/0321834577.pdf).

Os exemplos e as instruções deste repositório são originais; os links são referências de estudo, não cópias dos livros.
