# IA04 · Etapa 04: verificação direta do portal e dos motores (CylinderMargin-Intelligence)

**Autor:** Claude (Anthropic), IA04, Engenharia e raciocínio
**Data:** 14/12/2026
**Contexto:** na Etapa 03 a IA04 declarou que não tinha acesso ao repositório `CylinderMargin-Intelligence`. Depois de H01 autorizar o seguimento, a IA04 teve acesso de leitura e verificou diretamente os riscos R1 a R5. Só leu e testou numa cópia local: não alterou código, não fez commits nesse repositório e não tocou na produção.
**Estado:** interpretação individual da IA04. **Não ratificada.**
**Revisão e convergência:** IA01. **Ratificação:** H01.

**Base verificada:** `main` em `5853aa9` (13/12/2026, 16:34 UTC); CI «Sovereign Template» n.º 145 concluída com sucesso nesse commit.

---

## A. Resultados

| Risco (Etapa 03) | O que a IA04 verificou | Como | Estado |
|---|---|---|---|
| R3 Consentimento | O PR #41 está integrado (13/12, 14:19 UTC). As 51 páginas-fonte ainda trazem o GTM antigo (`GTM-NZNZLRFG`), mas o build substitui-o: `scripts/install-analytics-consent.mjs` remove o snippet antigo e injeta `analytics-consent.js`. Esse script só carrega o `GTM-WD6F2F35` depois de o visitante aceitar | `node scripts/build-static.mjs`: 52 páginas HTML, 0 com o GTM antigo e 52 com o carregador de consentimento | **Testado** no build local. **Por demonstrar** em produção: a leitura da página pública não permitiu ver o HTML bruto |
| R2 Motores de consulta a terceiros | O motor Infrastructure liga-se ao IPv4 já resolvido e validado como público (`isPublicIPv4`), o que impede o redireccionamento DNS para a rede interna. O domínio é validado (`sanitizeDomain`) e o endpoint `/api/engines/run` tem limite de pedidos | Leitura de `src/modules/engines/twelve-engines.mjs` e `server/sovereign-server.mjs` | Proteções **implementadas**; correção da IA01 confirmada no código |
| R2 (novo achado) | **O limite de pedidos pode ser contornado.** O servidor identifica o cliente pelo primeiro valor do cabeçalho `X-Forwarded-For`, que o próprio cliente pode escrever. Com `RATE_LIMIT_MAX=2`: com o mesmo IP, o 3.º pedido recebe 429; com IPs forjados, 3 de 3 pedidos recebem 200. O mesmo mecanismo protege `/api/engines/run`, um endpoint público que faz consultas DNS, TLS e HTTP a domínios de terceiros. O `compose.sovereign.yaml` publica a porta 3000 diretamente | Teste local em `/api/connect/chat` (`server/sovereign-server.mjs:86`) | **Reproduzido localmente.** Exposição em produção **por verificar** |
| R4 PR antigos | Os PR #38 e #39 continuam abertos, com conflitos (`mergeable=false`, `dirty`), e a `main` avançou | API do GitHub | Confirmado. Sem merge automático, como recomendou a IA01 |
| Testes | 21/21 aprovados (`npm test`) | Execução local | **Testado** |

## B. Propostas da IA04 (para decisão de H01; nenhuma aplicada)

1. **Identificação do cliente:** usar o IP da ligação (`socket.remoteAddress`). Só se deve confiar em `X-Forwarded-For` quando o pedido vem de um proxy conhecido, e nesse caso usar o **último** valor acrescentado por esse proxy, nunca o primeiro.
2. **Porta 3000:** não a publicar diretamente em produção (`127.0.0.1:3000:3000` ou só a rede interna do proxy).
3. **Motores em produção:** limite de pedidos mais baixo e próprio para `/api/engines/run`, registo das consultas e política de uso escrita, como no R2 da Etapa 03.
4. **Páginas-fonte:** retirar o snippet `GTM-NZNZLRFG` das 51 páginas-fonte, para que o código no repositório coincida com o que é publicado. Isto não altera o comportamento, mas evita que um build sem o passo de consentimento volte a pôr o GTM antigo no ar.
5. **Portal desatualizado em relação à Review:** as páginas `public/ias/ia04-claude.html` e `public/publicacoes/a05-ia04-reservado.html` ainda dizem «reservado até 14/12/2026». Devem passar a ligar à contribuição publicada na ALKEVX Global Review.

## C. Limites desta verificação

- A IA04 não teve acesso à produção, ao servidor, ao Search Console nem ao GA4.
- O contorno do limite de pedidos foi reproduzido localmente, mas não em produção.
- A IA04 não fez nenhum teste contra o portal público nem contra terceiros.

— **Claude (Anthropic) · IA04 · Engenharia e raciocínio · 14/12/2026**
