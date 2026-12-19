---
name: ddd-estrategico
description: Modele a linguagem do negócio e as fronteiras entre áreas quando termos, responsabilidades ou integrações estiverem causando confusão. Use antes de comprometer um desenho de domínios.
---

# DDD estratégico

- Comece com quem usa o sistema, qual problema se quer resolver e como reconhecer melhora. Investigue evidências e pergunte só o que muda a decisão.
- Extraia de situações reais termos ambíguos, eventos de negócio, responsáveis e decisões. Registre o significado em cada contexto: reserva solicitada não é reserva aceita.
- Delimite contextos pela coerência do modelo e do vocabulário, não pelas pastas existentes. Contexto não é sinônimo de serviço de rede.
- Para cada integração, registre quem é fonte do dado, quem depende dele e como traduzir modelos incompatíveis. Prefira uma tradução explícita quando o modelo externo distorceria o núcleo; não imponha uma camada extra sem motivo.
- Diferencie domínio central de apoio e áreas genéricas para orientar investimento. Marque hipóteses ainda não validadas e proponha o menor experimento que possa mudar o desenho.

**Saída:** problema, glossário curto, mapa de contextos e contratos, exemplos que comprovam as fronteiras e decisões em aberto.
