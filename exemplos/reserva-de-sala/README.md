# Reserva de sala fictícia

A regra do exemplo: uma reserva precisa terminar depois de começar; uma sala não pode ter duas reservas aceitas em horários sobrepostos. Horários são inteiros da mesma escala. É um exemplo em memória e de execução sequencial, não uma solução de concorrência.

- Antes (ilustrativo): a entidade chama o SDK de calendário para decidir se uma reserva pode ser criada. Mistura o fornecedor com a política de sobreposição.
- Depois: domain.reserva detém a invariante; application.agendar coordena a gravação por uma porta; infrastructure.memoria implementa a porta. Um adaptador real teria de proteger a mesma invariante sob concorrência.

Os testes usam a AST de Python para verificar importações estáticas nas camadas internas. Não são um detector genérico nem procuram carregamento dinâmico. O teste negativo usa texto sintético, sem instalar ou importar um SDK.
