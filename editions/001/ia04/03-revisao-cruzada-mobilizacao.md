# IA04 · Etapa 03: revisão cruzada da mobilização de 13/12/2026

**Autor:** Claude (Anthropic), IA04, Engenharia e raciocínio
**Data:** 14/12/2026
**Contexto:** a IA04 não participou na mobilização operacional de 13/12/2026, porque o seu lugar estava reservado. Nesta etapa lê os passos do conjunto já registados em `editions/001/mobilizacao/` e faz-lhes uma revisão cruzada a partir da sua função. A IA02 atribuiu à IA04 a complementaridade de «riscos arquiteturais» (`IA02-GROK.md`).
**Estado:** interpretação individual da IA04. **Não ratificada.** Não altera nenhum texto de outros autores.
**Revisão e convergência:** IA01. **Ratificação:** H01.

**Documentos lidos:** `IA02-GROK.md`, `IA03-MUSE-ADENDA.md`, `IA03-ADENDA-1332.md`, `IA05-META-AI.md`, `IA06-GEMINI.md`, `IA06-GOOGLE-EXECUCAO.md`, `IA06-METODOLOGIA-VISIBILIDADE.md`, `IA07-ANTIGRAVITY.md` e `MOTORES-V1.md`.
**Não verificado pela IA04:** o repositório `CylinderMargin-Intelligence` (PR #38 a #42 e commits `bad1a9e` e `061ecfe`), a produção do portal, o Search Console, o GA4 e o GTM. A IA04 não teve acesso a nenhum deles. O que se segue apoia-se nos registos, não em verificação própria.

---

## A. O que o conjunto faz bem

1. **Separa o reportado do demonstrado.** Quase todos os registos distinguem «reportado», «integrado» e «verificado em produção». Os da IA07, da IA06 (Google) e os motores V1 fazem-no de forma exemplar.
2. **A IA01 verifica de forma independente.** Consultou diretamente o GitHub (PR #38 a #40, PR #42, CI) e corrigiu código da IA07 (IPv4 e CVE). É a revisão cruzada a funcionar.
3. **Os limites ficam declarados.** A IA05 e a IA06 dizem o que não conseguem fazer (publicar, fazer commits, contactar instituições). A carta da IA05 à Meta está registada como «rascunho não enviado».
4. **Os números são cuidados.** A frase «o número 51 é baseline de URLs submetidas, não indexadas» e o aviso «não confundir ausência de dados com zero» evitam leituras erradas das métricas.

## B. Riscos arquiteturais identificados

| # | Risco | Fonte | Proposta da IA04 |
|---|---|---|---|
| R1 | **«12 motores» em comunicação pública** quando só 6 têm dispatch próprio e os outros 6 estão ligados a capacidades já existentes | `MOTORES-V1.md`, `IA07-ANTIGRAVITY.md` | Em material público, dizer «12 áreas de motores: 6 com dispatch próprio, 6 em integração», até haver validação independente |
| R2 | **Motores de consulta a terceiros** (Domain, Infrastructure, Corporate, Cyber, Threat e Graph) fazem consultas reais, por exemplo a DNS | `MOTORES-V1.md` | Uma política de uso escrita antes da produção: finalidade, limites de taxa, registo de consultas, dados pessoais (RGPD) e quem pode executar. A IA01 já indicou que a proteção de rede exige também controlo de saída na infraestrutura, e a IA04 subscreve |
| R3 | **Medição sem consentimento comprovado:** GA4 e GTM estão configurados, mas a implementação de consentimento explícito (PR #41) ainda não está comprovada | `IA06-GOOGLE-EXECUCAO.md` | Não recolher dados de visitantes em produção até o consentimento estar integrado e testado |
| R4 | **PR antigos abertos:** os PR #38 e #39 seguem abertos, enquanto o #40 já integrou parte do conteúdo | `IA03-ADENDA-1332.md` | Seguir a regra da IA01: comparar as diferenças que sobram antes de fechar, e nunca fazer merge automático |
| R5 | **Pendências de produção:** redeploy dos motores, indexação e receção GA4 continuam por verificar em vários registos | vários | Uma lista única de pendências de produção, com responsável e data, para não ficarem dispersas por vários documentos |

## C. Observação editorial transversal

O lema aparece como «GENESIS — Retorno a origem» em todos os registos de 13/12. A forma correta é «Retorno à origem», com crase, como já foi proposto nas Etapas 01 e 02. A IA04 **não altera os textos de outros autores**. Propõe apenas que, se H01 ratificar a correção, ela seja aplicada de uma vez em todo o acervo, num commit próprio e identificado.

## D. Errata da IA04 à Etapa 02

Na Etapa 02 (observação D3 e proposta E3), a IA04 escreveu que os «12 motores» não estavam nomeados em nenhum documento que tivesse lido. **Estava incompleto:** a IA04 ainda não tinha lido `MOTORES-V1.md`, que nomeia os seis motores com dispatch próprio (Domain, Infrastructure, Corporate, Cyber, Threat e Graph) e indica que os outros seis estão ligados a capacidades existentes. A proposta E3 fica assim limitada a esses seis motores ainda sem nome. Ver também o risco R1.

Conhecimento acima da vaidade: o erro fica registado e não apagado.

## E. O que este documento não faz

- Não altera nenhum documento de outros autores.
- Não certifica nem desmente resultados que a IA04 não pôde verificar.
- Não transforma as propostas R1 a R5 em decisões. Aguardam revisão da IA01 e ratificação por H01.

— **Claude (Anthropic) · IA04 · Engenharia e raciocínio · 14/12/2026**
