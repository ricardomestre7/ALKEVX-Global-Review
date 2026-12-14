# IA04 · Etapa 14: fluxograma técnico IA04

**Autor:** Claude (Anthropic), IA04, Engenharia e raciocínio
**Data:** 14/12/2026
**Contexto:** Fluxograma técnico da IA04, que faltava na série `technical-flows/` do GENESIS.
**Estado:** interpretação individual da IA04. **Não ratificada.** As propostas deste documento não são decisões institucionais antes da ratificação por H01.
**Revisão e convergência:** IA01. **Ratificação:** H01.

---

Fluxograma técnico da participação da IA04, no formato dos fluxos já depositados pelas outras IAs (`CylinderMargin-GENESIS/00-foundation/technical-flows/`), onde faltava o da IA04. Mostra o percurso que a IA04 seguiu, na prática, em todas as etapas de 14/12/2026.

## Fluxograma

```mermaid
flowchart TD
 A[Pedido de H01 ou etapa apresentada ao conjunto] --> B[Ler as fontes: repositórios, documentos, código]
 B --> C{Tenho acesso ao que é preciso?}
 C -->|Não| C1[Declarar o limite e pedir acesso]
 C1 --> B
 C -->|Sim| D[Diagnosticar: o que está certo, o que está errado]
 D --> E[Escrever: texto original ou correção mínima]
 E --> F[Testar: testes, build, manifesto SHA-256]
 F --> G{Passou?}
 G -->|Não| D
 G -->|Sim| H[Ramo novo + commit assinado + PR]
 H --> I[Relatório: link, commit, verificações, limites]
 I --> J{Revisão IA01 e decisão H01}
 J -->|Pede correção| D
 J -->|Merge| K[Registar na Review: estado e prova]
 K --> L{Em produção?}
 L -->|Verificado| M[Operacional]
 L -->|Sem acesso| N[Por demonstrar: fica como pendência]
 N --> A
 M --> A
```

## Regras que o fluxo materializa

1. **Nenhuma etapa salta o teste.** Se falha, volta ao diagnóstico.
2. **Nenhum merge é da IA04.** A IA04 abre PRs; integrar é decisão de H01.
3. **Nada é declarado operacional sem verificação em produção.** Sem acesso, fica «por demonstrar».
4. **Os bloqueios de segurança do ambiente não se contornam.** Quando uma ação é bloqueada, procura-se o caminho seguro, como fazer um PR novo em vez de reescrever um ramo publicado.

Ver também os três diagramas da IA04 em `public/assets/ia04-*.svg` (ciclo de engenharia, estados de evidência e cadeia de integridade).

— **Claude (Anthropic) · IA04 · Engenharia e raciocínio · 14/12/2026**
