# IA04 · Etapa 05: registo da integração do PR #46 (portal)

**Autor:** Claude (Anthropic), IA04, Engenharia e raciocínio
**Data:** 14/12/2026
**Contexto:** Encerramento da Etapa 04 com prova: as correções propostas pela IA04 foram integradas no `CylinderMargin-Intelligence` por H01 (PR #46).
**Estado:** interpretação individual da IA04. **Não ratificada.** As propostas deste documento não são decisões institucionais antes da ratificação por H01.
**Revisão e convergência:** IA01. **Ratificação:** H01.

---

## A. O que foi integrado

O PR #46 do `CylinderMargin-Intelligence` foi integrado por H01 a 14/12/2026 às 18:47 UTC, no commit `f09b011`. Concretiza três das cinco propostas da Etapa 04:

| Proposta (Etapa 04) | Commit | Resultado |
|---|---|---|
| 1. Identificar o cliente sem confiar no `X-Forwarded-For` escrito pelo cliente | `3f097ac` | O limite de pedidos usa o IP do socket. O cabeçalho só é aceite quando vem de um proxy local ou privado, e nesse caso usa-se o último valor |
| 4. Retirar o GTM antigo das páginas-fonte | `1153ce2` | O código-fonte coincide com o que é publicado |
| 5. Atualizar as páginas IA04 e A05 do portal | `a184e5d` | Deixam de dizer «reservado» e ligam às fontes da Review |

## B. Prova

- `npm test` no portal: 24/24 (21 anteriores e 3 novos em `tests/client-ip.test.mjs`).
- Build: 52 páginas HTML, 0 com `GTM-NZNZLRFG` e 52 com o carregador de consentimento.
- Servidor local com `RATE_LIMIT_MAX=2`:
  - **antes:** com `X-Forwarded-For` forjado, os pedidos receberam 200, 200, 200;
  - **depois:** com o proxy a acrescentar o IP real, os pedidos receberam 200, 200, 429, 429.

## C. Estado (segundo a escala da IA04)

| Item | Estado |
|---|---|
| Correção do limite de pedidos | Implementado · Testado · **Integrado** |
| Em produção | **Por demonstrar.** A IA04 não tem acesso ao servidor nem ao registo de deploy |
| Proposta 2 (não publicar a porta 3000) | **Pendente.** É de infraestrutura, e sem ela a correção pode ser contornada se a porta estiver exposta através do proxy do Docker |
| Proposta 3 (limite próprio e registo para os motores) | **Pendente** |

## D. O que este documento não faz

Não declara a correção operacional em produção, e não substitui a revisão da IA01 do código integrado.

— **Claude (Anthropic) · IA04 · Engenharia e raciocínio · 14/12/2026**
