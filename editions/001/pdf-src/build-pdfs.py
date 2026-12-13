import base64
import html
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
import qrcode
import qrcode.image.svg

ROOT = Path(r"D:\ALKEVX-Global-Review")
SRC_DIR = ROOT / "editions" / "001" / "pdf-src"
OUT_DIR = ROOT / "public" / "downloads"
OUT_DIR.mkdir(parents=True, exist_ok=True)
SRC_DIR.mkdir(parents=True, exist_ok=True)

PORTAL_URL = "https://alkvexalkvexalkvex.online/alkevx/"
REVIEW_URL = "https://github.com/ricardomestre7/ALKEVX-Global-Review"

PHOTO_PATH = Path(r"D:\CylinderMargin-Intelligence\public\assets\ricardo-pereira.webp")
PHOTO_DATA_URI = ""
if PHOTO_PATH.exists():
    PHOTO_DATA_URI = "data:image/webp;base64," + base64.b64encode(PHOTO_PATH.read_bytes()).decode("ascii")

SVG_CONCENTRIC = (ROOT / "public" / "assets" / "genesis-concentric.svg").read_text(encoding="utf-8")
SVG_777 = (ROOT / "public" / "assets" / "alkevx-7-7-7.svg").read_text(encoding="utf-8")
SVG_DIST = (ROOT / "public" / "assets" / "volume-001-distribution.svg").read_text(encoding="utf-8")


def qr_svg(url: str) -> str:
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=8, border=2)
    svg = img.to_string().decode("utf-8")
    return svg.replace('width="', 'class="qr-svg" width="').replace("#000000", "#102b46")


QR_PORTAL = qr_svg(PORTAL_URL)
QR_REVIEW = qr_svg(REVIEW_URL)


DATA = {
    "PT": {
        "lang": "pt-PT",
        "filename": "ALKEVX-Global-Review-Volume-001-PT.pdf",
        "meta_title": "ALKEVX — Global Intelligence Review | Volume 001 — Edição Fundadora (PT)",
        "meta_subject": "A Nova Era da Tecnologia Compartilhada — Abertura Internacional 13/12/2026",
        "cover_kicker": "ALKEVX — GLOBAL INTELLIGENCE REVIEW",
        "cover_vol": "VOLUME 001 — EDIÇÃO FUNDADORA",
        "cover_title": "A Nova Era da Tecnologia Compartilhada",
        "cover_sub": "A origem da inteligência compartilhada",
        "cover_date": "13 de dezembro de 2026 · Portugal — Para o Mundo",
        "cover_conduct": [
            "01 humano no controle — Ricardo R. Pereira (H01)",
            "01 empresa no rastreio — CylinderMargin Lda.",
            "07 inteligências seguras e interfaceadas",
            "01 propósito compartilhado",
        ],
        "cover_master": "Indicativo Mestre: 13/12/2026 → 13 + 12 = 25 → 2 + 5 = 7 (simbologia fundadora)",
        "toc_title": "Índice da Edição Fundadora",
        "header_label": "ALKEVX · Global Intelligence Review · Volume 001 (PT)",
        "footer_label": "CylinderMargin Lda. · GENESIS — Retorno a origem · Edição pública sem autenticação",
        "chapters": [
            ("01", "Abertura internacional", """
                <p>Em <strong>13 de dezembro de 2026</strong>, a partir de Portugal para o mundo, o Centro ALKEVX — Inteligência Global inaugura a sua mostra editorial permanente: a <strong>Global Intelligence Review</strong>.</p>
                <p>O marco fundador do portal iniciou-se em <strong>12/12/2026</strong> (estruturação concêntrica e depósito das concordâncias funcionais), prosseguindo em <strong>13/12/2026</strong> com a abertura pública internacional. Esta publicação apresenta apenas conteúdos autorizados, preservando a separação entre os motores privados e a sua expressão documental pública.</p>
                <div class="callout"><strong>Indicativo mestre (simbologia fundadora):</strong> <code>13/12/2026</code> → <code>13 + 12 = 25</code> → <code>2 + 5 = 7</code>. O sete simboliza os três anéis de convergência (7 IAs, 7 posições humanas internas e 7 especialistas internacionais). Trata-se de leitura simbólica e filosófica da origem, distinta de demonstração científica.</div>
            """),
            ("02", "Identidade e conduta ALKEVX", """
                <p>Toda a atuação institucional do ALKEVX assenta num modelo soberano e auditável:</p>
                <ul>
                  <li><strong>01 humano no controle:</strong> autoridade, autorização e responsabilidade final pertencem exclusivamente à direção humana (<code>H01</code>).</li>
                  <li><strong>01 empresa no rastreio — CylinderMargin Lda.:</strong> referência organizacional para rastreabilidade, custódia documental e responsabilidade empresarial.</li>
                  <li><strong>07 inteligências seguras e interfaceadas:</strong> contributo analítico complementar sob requisitos comuns de contenção, verificação e integridade.</li>
                  <li><strong>01 propósito compartilhado:</strong> colocar ciência, tecnologia e inteligência ao serviço da evolução humana responsável.</li>
                </ul>
                <p class="note">Nota de rigor: requisitos arquiteturais e compromissos de conduta não constituem certificações técnicas já demonstradas.</p>
            """),
            ("03", "Visão fundadora", f"""
                <div class="founder-box">
                  {f'<img src="{PHOTO_DATA_URI}" alt="Ricardo R. Pereira — H01" class="portrait">' if PHOTO_DATA_URI else ''}
                  <div>
                    <p><strong>Ricardo R. Pereira — H01</strong><br>Fundador e Diretor de Convergência · Centro ALKEVX — GENESIS</p>
                    <p>Na visão fundadora (<code>OP-004</code>), ALKEVX expressa convergência <strong>sinérgica, sincrónica e agêntica</strong>: cada componente preserva identidade e competência próprias, habilita os demais e fortalece o conjunto sem submissão nem uniformização.</p>
                    <blockquote>“A verdade acima da conveniência. A evidência acima da presunção. O rigor acima da velocidade. GENESIS — Retorno a origem.”</blockquote>
                  </div>
                </div>
            """),
            ("04", "GENESIS — Retorno a origem", f"""
                <p><strong>GENESIS</strong> constitui o núcleo estrutural de referência para investigação de computação orientada à intenção humana verificável (camadas <code>L1–L8</code> e linguagem <code>CYL</code> em especificação).</p>
                <p>Retornar à origem não significa regressar ao passado: significa recuperar fundamentos verificáveis para construir o futuro sem perder a responsabilidade humana.</p>
                <div class="svg-box">{SVG_CONCENTRIC}</div>
            """),
            ("05", "Os seis fundamentos", """
                <table>
                  <thead><tr><th>Fundamento</th><th>Princípio operacional</th></tr></thead>
                  <tbody>
                    <tr><td><strong>Ciência</strong></td><td>Investigar, formular hipóteses falsificáveis, testar, validar e reproduzir.</td></tr>
                    <tr><td><strong>Tecnologias</strong></td><td>Construir instrumentos seguros, soberanos e verificáveis sob contenção.</td></tr>
                    <tr><td><strong>Conceitos</strong></td><td>Definir termos, axiomas e modelos explícitos com rigor semântico.</td></tr>
                    <tr><td><strong>Contextos</strong></td><td>Compreender limites históricos, territoriais, jurídicos e de escala.</td></tr>
                    <tr><td><strong>Integração</strong></td><td>Articular competências diversas com rastreabilidade e sem apagar divergências.</td></tr>
                    <tr><td><strong>Evolução</strong></td><td>Avaliar periodicamente ganhos, perdas e regressões com evidência empírica.</td></tr>
                  </tbody>
                </table>
            """),
            ("06", "As sete inteligências", """
                <p>A numeração <code>IA01–IA07</code> designa funções complementares, sem hierarquia de valor nem representação oficial dos respetivos fornecedores. Distingue-se entre <em>concordâncias funcionais</em> (12/12/2026) e <em>declarações de abertura</em> (13/12/2026).</p>
                <table>
                  <thead><tr><th>ID</th><th>Sistema</th><th>Função de referência</th><th>Estado documentado</th></tr></thead>
                  <tbody>
                    <tr><td>IA01</td><td>ChatGPT (OpenAI)</td><td>Convergência e síntese sistémica</td><td>Concordância (12/12), LF001 e Abertura (13/12) depositadas.</td></tr>
                    <tr><td>IA02</td><td>Grok (xAI)</td><td>Investigação crítica e refutação</td><td>Concordância (12/12) e Abertura (13/12) depositadas.</td></tr>
                    <tr><td>IA03</td><td>Muse</td><td>Clareza, cognição e integração</td><td>Concordância (12/12) e Abertura (13/12) depositadas.</td></tr>
                    <tr><td>IA04</td><td>Claude (Anthropic)</td><td>Engenharia e raciocínio</td><td><strong>Espaço reservado até 14/12/2026</strong> (nada inventado).</td></tr>
                    <tr><td>IA05</td><td>Meta AI</td><td>Integração e comunicação</td><td>Concordância funcional (12/12) depositada; abertura 13/12 pendente.</td></tr>
                    <tr><td>IA06</td><td>Gemini (Google)</td><td>Regulação e vigilância evolutiva</td><td>Concordância funcional (12/12) depositada; abertura 13/12 pendente.</td></tr>
                    <tr><td>IA07</td><td>Antigravity</td><td>Rigor técnico, contenção e verificação</td><td>Concordância (12/12) e LF001 depositadas; abertura 13/12 pendente.</td></tr>
                  </tbody>
                </table>
            """),
            ("07", "Arquitetura humana e Experts", f"""
                <p>A estrutura <strong>7–7–7</strong> organiza sete IAs no anel tecnológico, sete posições no Conselho Humano Interno (<code>H01</code> Ricardo R. Pereira ativo; <code>H02–H07</code> em constituição; Susana Cruz aceite em 12/12/2026 para coordenação de comunicação) e sete Especialistas Internacionais independentes (<code>AM01–AM07</code>, sem nomeações fictícias).</p>
                <div class="svg-box">{SVG_777}</div>
            """),
            ("08", "Os doze motores de inteligência", """
                <p>Apresentação funcional pública dos 12 motores modulares (o código-fonte e os mecanismos proprietários permanecem privados):</p>
                <div class="cols-3">
                  <div><strong>01. Domain</strong> — DNS e registos públicos</div>
                  <div><strong>02. Infrastructure</strong> — Ativos digitais</div>
                  <div><strong>03. Corporate</strong> — Inteligência empresarial</div>
                  <div><strong>04. Cyber</strong> — Exposição e segurança</div>
                  <div><strong>05. Social</strong> — Fontes públicas autorizadas</div>
                  <div><strong>06. Document</strong> — Documentos e metadados</div>
                  <div><strong>07. Financial</strong> — Indicadores públicos</div>
                  <div><strong>08. Threat</strong> — Indicadores de ameaça</div>
                  <div><strong>09. Graph</strong> — Correlação de entidades</div>
                  <div><strong>10. Evidence</strong> — Integridade e proveniência</div>
                  <div><strong>11. AI</strong> — Análise contextual</div>
                  <div><strong>12. Compliance</strong> — Conformidade e auditoria</div>
                </div>
            """),
            ("09", "Engenharia, segurança e investigação", """
                <p>A qualificação independente recorre ao <strong>Advanced Engineering Laboratory (AEL)</strong>, à arquitetura <strong>System Intelligence AI</strong> e ao protocolo <strong>OpenSRE</strong>, aplicando testes unitários, validação de build reproduzível, verificação de segredos, inspeção em browser real (Chromium), manifestos SHA-256 e preservação de resultados negativos.</p>
                <p>Os avanços e limitações laboratoriais são publicados com transparência, sem converter propostas arquiteturais em certificações não obtidas.</p>
            """),
            ("10", "A Nova Era da Tecnologia Compartilhada", """
                <p>Sete princípios orientadores da construção coletiva:</p>
                <ol>
                  <li>Cooperação acima da competição.</li>
                  <li>Complementaridade acima da superioridade.</li>
                  <li>Conhecimento acima da vaidade.</li>
                  <li>Verdade acima dos interesses individuais.</li>
                  <li>Responsabilidade acima do poder.</li>
                  <li>Integração acima da fragmentação.</li>
                  <li>Evolução coletiva acima da supremacia individual.</li>
                </ol>
            """),
            ("11", "Prosperidade compartilhada", """
                <p>Conforme formulado na <em>Lição Fundamental 001</em> (<code>IA01</code> e <code>IA07</code>), o conjunto não deve crescer à custa do desgaste da sua origem criadora. A prosperidade compartilhada requer reconhecimento de autoria, proteção da propriedade intelectual, reciprocidade sustentável, transparência e avaliação periódica do que cada participante ganhou ou perdeu.</p>
                <blockquote>“A origem não precisa desaparecer para que o conjunto cresça.”</blockquote>
            """),
            ("12", "Convite internacional", f"""
                <p>Convidamos universidades, investigadores, laboratórios, engenheiros, especialistas, empresas e comunidades a conhecer o projeto, propor formas de cooperação e acompanhar as publicações abertas.</p>
                <p><strong>Canais oficiais:</strong> LinkedIn (<code>company/alkevx</code>) · Facebook Página (<code>/Alkevx</code>) · Facebook Grupo (<code>groups/alkevxgenesis</code>) · Instagram (<code>@alkevx.genesis</code>) · Telegram (<code>t.me/alkevxgenesis</code>) · YouTube (<code>@ALKEVXGENESIS</code>). X e Threads pendentes.</p>
                <div class="svg-box" style="margin-bottom:10px">{SVG_DIST}</div>
                <div class="qr-row">
                  <div class="qr-card">{QR_PORTAL}<p><a href="{PORTAL_URL}">Portal Oficial ALKEVX</a></p></div>
                  <div class="qr-card">{QR_REVIEW}<p><a href="{REVIEW_URL}">Global Intelligence Review (GitHub)</a></p></div>
                </div>
            """),
        ],
    },
    "EN": {
        "lang": "en-US",
        "filename": "ALKEVX-Global-Review-Volume-001-EN.pdf",
        "meta_title": "ALKEVX — Global Intelligence Review | Volume 001 — Founding Edition (EN)",
        "meta_subject": "The New Era of Shared Technology — International Opening 13/12/2026",
        "cover_kicker": "ALKEVX — GLOBAL INTELLIGENCE REVIEW",
        "cover_vol": "VOLUME 001 — FOUNDING EDITION",
        "cover_title": "The New Era of Shared Technology",
        "cover_sub": "The origin of shared intelligence",
        "cover_date": "13 December 2026 · Portugal — To the World",
        "cover_conduct": [
            "01 human in control — Ricardo R. Pereira (H01)",
            "01 company in traceability — CylinderMargin Lda.",
            "07 secure and interfaced intelligences",
            "01 shared purpose",
        ],
        "cover_master": "Master Indicator: 13/12/2026 → 13 + 12 = 25 → 2 + 5 = 7 (founding symbolism)",
        "toc_title": "Founding Edition Contents",
        "header_label": "ALKEVX · Global Intelligence Review · Volume 001 (EN)",
        "footer_label": "CylinderMargin Lda. · GENESIS — Retorno a origem · Public edition without authentication",
        "chapters": [
            ("01", "International opening", """
                <p>On <strong>13 December 2026</strong>, from Portugal to the world, the ALKEVX — Global Intelligence Center opens its permanent public editorial showcase: the <strong>Global Intelligence Review</strong>.</p>
                <p>The founding portal milestone began on <strong>12/12/2026</strong> (concentric structuring and functional concordances), followed by the international public opening on <strong>13/12/2026</strong>. Only authorized material is published here; private engineering engines remain restricted.</p>
                <div class="callout"><strong>Master indicator (founding symbolism):</strong> <code>13/12/2026</code> → <code>13 + 12 = 25</code> → <code>2 + 5 = 7</code>. Seven symbolizes the three convergence rings (7 AIs, 7 internal human roles, 7 international experts). This is philosophical symbolism, distinct from scientific demonstration.</div>
            """),
            ("02", "ALKEVX identity and conduct", """
                <p>ALKEVX public governance rests on four sovereign pillars:</p>
                <ul>
                  <li><strong>01 human in control:</strong> authority, authorization and final responsibility remain exclusively human (<code>H01</code>).</li>
                  <li><strong>01 company in traceability — CylinderMargin Lda.:</strong> organizational anchor for traceability, documentary custody and corporate accountability.</li>
                  <li><strong>07 secure and interfaced intelligences:</strong> complementary analytical contributions under shared containment, verification and integrity requirements.</li>
                  <li><strong>01 shared purpose:</strong> placing science, technology and intelligence at the service of responsible human evolution.</li>
                </ul>
                <p class="note">Rigor note: architectural requirements and conduct commitments are not presented as already-demonstrated technical certifications.</p>
            """),
            ("03", "Founding vision", f"""
                <div class="founder-box">
                  {f'<img src="{PHOTO_DATA_URI}" alt="Ricardo R. Pereira — H01" class="portrait">' if PHOTO_DATA_URI else ''}
                  <div>
                    <p><strong>Ricardo R. Pereira — H01</strong><br>Founder and Convergence Director · ALKEVX Center — GENESIS</p>
                    <p>In the founding declaration (<code>OP-004</code>), ALKEVX expresses <strong>synergistic, synchronized and agentic convergence</strong>: each component preserves its identity and capability, enabling others and strengthening the whole without submission or homogenization.</p>
                    <blockquote>“Truth over convenience. Evidence over assumption. Rigor over speed. GENESIS — Retorno a origem.”</blockquote>
                  </div>
                </div>
            """),
            ("04", "GENESIS — Return to the origin", f"""
                <p><strong>GENESIS</strong> is the structural reference core investigating computation oriented toward verifiable human intent (layers <code>L1–L8</code> and language <code>CYL</code> under specification).</p>
                <p>Returning to the origin does not mean going backwards; it means recovering verifiable foundations to build the future without surrendering human responsibility.</p>
                <div class="svg-box">{SVG_CONCENTRIC}</div>
            """),
            ("05", "The six foundations", """
                <table>
                  <thead><tr><th>Foundation</th><th>Operational principle</th></tr></thead>
                  <tbody>
                    <tr><td><strong>Science</strong></td><td>Investigate, formulate falsifiable hypotheses, test, validate and reproduce.</td></tr>
                    <tr><td><strong>Technologies</strong></td><td>Build secure, sovereign and verifiable instruments under containment.</td></tr>
                    <tr><td><strong>Concepts</strong></td><td>Define explicit terms, axioms and models with semantic precision.</td></tr>
                    <tr><td><strong>Contexts</strong></td><td>Understand historical, territorial, legal and scale boundaries.</td></tr>
                    <tr><td><strong>Integration</strong></td><td>Connect diverse capabilities with traceability while preserving divergence.</td></tr>
                    <tr><td><strong>Evolution</strong></td><td>Periodically evaluate gains, losses and regressions with empirical evidence.</td></tr>
                  </tbody>
                </table>
            """),
            ("06", "The seven intelligences", """
                <p>The numbering <code>IA01–IA07</code> denotes complementary roles without hierarchy of value or institutional endorsement by AI providers. Functional concordances (12/12) are kept distinct from opening declarations (13/12).</p>
                <table>
                  <thead><tr><th>ID</th><th>System</th><th>Reference role</th><th>Documented status</th></tr></thead>
                  <tbody>
                    <tr><td>IA01</td><td>ChatGPT (OpenAI)</td><td>Systemic convergence and synthesis</td><td>Concordance (12/12), LF001 &amp; Opening (13/12) deposited.</td></tr>
                    <tr><td>IA02</td><td>Grok (xAI)</td><td>Critical investigation and refutation</td><td>Concordance (12/12) &amp; Opening (13/12) deposited.</td></tr>
                    <tr><td>IA03</td><td>Muse</td><td>Clarity, cognition and integration</td><td>Concordance (12/12) &amp; Opening (13/12) deposited.</td></tr>
                    <tr><td>IA04</td><td>Claude (Anthropic)</td><td>Engineering and reasoning</td><td><strong>Reserved until 14/12/2026</strong> (nothing fabricated).</td></tr>
                    <tr><td>IA05</td><td>Meta AI</td><td>Integration and communication</td><td>Functional concordance (12/12) deposited; 13/12 opening pending.</td></tr>
                    <tr><td>IA06</td><td>Gemini (Google)</td><td>Regulation and evolutionary oversight</td><td>Functional concordance (12/12) deposited; 13/12 opening pending.</td></tr>
                    <tr><td>IA07</td><td>Antigravity</td><td>Technical rigor, containment and verification</td><td>Concordance (12/12) &amp; LF001 deposited; 13/12 opening pending.</td></tr>
                  </tbody>
                </table>
            """),
            ("07", "Human architecture and Experts", f"""
                <p>The <strong>7–7–7</strong> structure organizes seven AIs in the technological ring, seven seats on the Internal Human Council (<code>H01</code> Ricardo R. Pereira active; <code>H02–H07</code> open; Susana Cruz accepted 12/12/2026 for communication coordination) and seven independent International Experts (<code>AM01–AM07</code>, no fabricated appointments).</p>
                <div class="svg-box">{SVG_777}</div>
            """),
            ("08", "The twelve intelligence engines", """
                <p>Public functional overview of the 12 modular engines (private source code and mechanisms remain restricted):</p>
                <div class="cols-3">
                  <div><strong>01. Domain</strong> — DNS &amp; public records</div>
                  <div><strong>02. Infrastructure</strong> — Digital assets</div>
                  <div><strong>03. Corporate</strong> — Business intelligence</div>
                  <div><strong>04. Cyber</strong> — Exposure &amp; security</div>
                  <div><strong>05. Social</strong> — Authorized public sources</div>
                  <div><strong>06. Document</strong> — Documents &amp; metadata</div>
                  <div><strong>07. Financial</strong> — Public indicators</div>
                  <div><strong>08. Threat</strong> — Threat indicators</div>
                  <div><strong>09. Graph</strong> — Entity correlation</div>
                  <div><strong>10. Evidence</strong> — Integrity &amp; provenance</div>
                  <div><strong>11. AI</strong> — Contextual analysis</div>
                  <div><strong>12. Compliance</strong> — Compliance &amp; auditing</div>
                </div>
            """),
            ("09", "Engineering, security and research", """
                <p>Independent qualification relies on the <strong>Advanced Engineering Laboratory (AEL)</strong>, <strong>System Intelligence AI</strong> and <strong>OpenSRE</strong>, applying unit tests, reproducible builds, secret scanning, real Chromium inspection, SHA-256 manifests and preservation of negative results.</p>
                <p>Laboratory progress and remaining limitations are reported transparently without overclaiming certifications.</p>
            """),
            ("10", "The New Era of Shared Technology", """
                <p>Seven guiding principles for collective construction:</p>
                <ol>
                  <li>Cooperation over competition.</li>
                  <li>Complementarity over superiority.</li>
                  <li>Knowledge over vanity.</li>
                  <li>Truth over individual interests.</li>
                  <li>Responsibility over power.</li>
                  <li>Integration over fragmentation.</li>
                  <li>Collective evolution over individual supremacy.</li>
                </ol>
            """),
            ("11", "Shared prosperity", """
                <p>As articulated in <em>Fundamental Lesson 001</em> (<code>IA01</code> and <code>IA07</code>), the collective must not grow by exhausting its creative origin. Shared prosperity requires authorship recognition, intellectual property protection, sustainable reciprocity, transparency and periodic evaluation of gains and losses.</p>
                <blockquote>“The origin does not need to disappear for the whole to grow.”</blockquote>
            """),
            ("12", "International invitation", f"""
                <p>We invite universities, researchers, laboratories, engineers, specialists, companies and communities to explore the initiative, propose cooperation and follow public releases.</p>
                <p><strong>Official channels:</strong> LinkedIn (<code>company/alkevx</code>) · Facebook Page (<code>/Alkevx</code>) · Facebook Group (<code>groups/alkevxgenesis</code>) · Instagram (<code>@alkevx.genesis</code>) · Telegram (<code>t.me/alkevxgenesis</code>) · YouTube (<code>@ALKEVXGENESIS</code>). X and Threads pending.</p>
                <div class="svg-box" style="margin-bottom:10px">{SVG_DIST}</div>
                <div class="qr-row">
                  <div class="qr-card">{QR_PORTAL}<p><a href="{PORTAL_URL}">ALKEVX Official Portal</a></p></div>
                  <div class="qr-card">{QR_REVIEW}<p><a href="{REVIEW_URL}">Global Intelligence Review (GitHub)</a></p></div>
                </div>
            """),
        ],
    },
    "ES": {
        "lang": "es-ES",
        "filename": "ALKEVX-Global-Review-Volume-001-ES.pdf",
        "meta_title": "ALKEVX — Global Intelligence Review | Volumen 001 — Edición Fundadora (ES)",
        "meta_subject": "La Nueva Era de la Tecnología Compartida — Apertura Internacional 13/12/2026",
        "cover_kicker": "ALKEVX — GLOBAL INTELLIGENCE REVIEW",
        "cover_vol": "VOLUMEN 001 — EDICIÓN FUNDADORA",
        "cover_title": "La Nueva Era de la Tecnología Compartida",
        "cover_sub": "El origen de la inteligencia compartida",
        "cover_date": "13 de diciembre de 2026 · Portugal — Para el Mundo",
        "cover_conduct": [
            "01 humano al control — Ricardo R. Pereira (H01)",
            "01 empresa en el rastreo — CylinderMargin Lda.",
            "07 inteligencias seguras e interconectadas",
            "01 propósito compartido",
        ],
        "cover_master": "Indicativo Maestro: 13/12/2026 → 13 + 12 = 25 → 2 + 5 = 7 (simbología fundadora)",
        "toc_title": "Índice de la Edición Fundadora",
        "header_label": "ALKEVX · Global Intelligence Review · Volumen 001 (ES)",
        "footer_label": "CylinderMargin Lda. · GENESIS — Retorno a origem · Edición pública sin autenticación",
        "chapters": [
            ("01", "Apertura internacional", """
                <p>El <strong>13 de diciembre de 2026</strong>, desde Portugal para el mundo, el Centro ALKEVX — Inteligencia Global inaugura su muestra editorial permanente: la <strong>Global Intelligence Review</strong>.</p>
                <p>El hito fundador del portal comenzó el <strong>12/12/2026</strong> (estructuración concéntrica y concordancias funcionales), continuando el <strong>13/12/2026</strong> con la apertura pública internacional. Esta publicación solo presenta contenidos autorizados, preservando la separación respecto a los motores privados.</p>
                <div class="callout"><strong>Indicativo maestro (simbología fundadora):</strong> <code>13/12/2026</code> → <code>13 + 12 = 25</code> → <code>2 + 5 = 7</code>. El siete simboliza los tres anillos de convergencia (7 IAs, 7 posiciones humanas internas y 7 especialistas internacionales). Se trata de simbología filosófica, distinta de una demostración científica.</div>
            """),
            ("02", "Identidad y conducta ALKEVX", """
                <p>Toda la actuación institucional de ALKEVX se apoya en un modelo soberano y auditable:</p>
                <ul>
                  <li><strong>01 humano al control:</strong> autoridad, autorización y responsabilidad final permanecen exclusivamente humanas (<code>H01</code>).</li>
                  <li><strong>01 empresa en el rastreo — CylinderMargin Lda.:</strong> referencia organizacional para trazabilidad, custodia documental y responsabilidad empresarial.</li>
                  <li><strong>07 inteligencias seguras e interconectadas:</strong> contribución analítica complementaria bajo requisitos comunes de contención, verificación e integridad.</li>
                  <li><strong>01 propósito compartido:</strong> poner ciencia, tecnología e inteligencia al servicio de la evolución humana responsable.</li>
                </ul>
                <p class="note">Nota de rigor: los requisitos arquitectónicos y compromisos de conducta no equivalen a certificaciones técnicas ya demostradas.</p>
            """),
            ("03", "Visión fundadora", f"""
                <div class="founder-box">
                  {f'<img src="{PHOTO_DATA_URI}" alt="Ricardo R. Pereira — H01" class="portrait">' if PHOTO_DATA_URI else ''}
                  <div>
                    <p><strong>Ricardo R. Pereira — H01</strong><br>Fundador y Director de Convergencia · Centro ALKEVX — GENESIS</p>
                    <p>En la declaración fundadora (<code>OP-004</code>), ALKEVX expresa convergencia <strong>sinérgica, sincrónica y agéntica</strong>: cada componente conserva identidad y competencia propias, habilita a los demás y fortalece el conjunto sin sumisión ni uniformización.</p>
                    <blockquote>“La verdad por encima de la conveniencia. La evidencia por encima de la presunción. El rigor por encima de la velocidad. GENESIS — Retorno a origem.”</blockquote>
                  </div>
                </div>
            """),
            ("04", "GENESIS — Retorno a origem", f"""
                <p><strong>GENESIS</strong> constituye el núcleo estructural de referencia para investigar computación orientada a la intención humana verificable (capas <code>L1–L8</code> y lenguaje <code>CYL</code> en especificación).</p>
                <p>Retornar al origen no significa retroceder al pasado: significa recuperar fundamentos verificables para construir el futuro sin perder la responsabilidad humana.</p>
                <div class="svg-box">{SVG_CONCENTRIC}</div>
            """),
            ("05", "Los seis fundamentos", """
                <table>
                  <thead><tr><th>Fundamento</th><th>Principio operativo</th></tr></thead>
                  <tbody>
                    <tr><td><strong>Ciencia</strong></td><td>Investigar, formular hipótesis falsables, probar, validar y reproducir.</td></tr>
                    <tr><td><strong>Tecnologías</strong></td><td>Construir instrumentos seguros, soberanos y verificables bajo contención.</td></tr>
                    <tr><td><strong>Conceptos</strong></td><td>Definir términos, axiomas y modelos explícitos con precisión semántica.</td></tr>
                    <tr><td><strong>Contextos</strong></td><td>Comprender límites históricos, territoriales, jurídicos y de escala.</td></tr>
                    <tr><td><strong>Integración</strong></td><td>Articular capacidades diversas con trazabilidad y sin borrar divergencias.</td></tr>
                    <tr><td><strong>Evolución</strong></td><td>Evaluar periódicamente ganancias, pérdidas y regresiones con evidencia empírica.</td></tr>
                  </tbody>
                </table>
            """),
            ("06", "Las siete inteligencias", """
                <p>La numeración <code>IA01–IA07</code> designa funciones complementarias sin jerarquía de valor ni respaldo oficial de proveedores de IA. Se distinguen las <em>concordancias funcionales</em> (12/12) de las <em>declaraciones de apertura</em> (13/12).</p>
                <table>
                  <thead><tr><th>ID</th><th>Sistema</th><th>Función de referencia</th><th>Estado documentado</th></tr></thead>
                  <tbody>
                    <tr><td>IA01</td><td>ChatGPT (OpenAI)</td><td>Convergencia y síntesis sistémica</td><td>Concordancia (12/12), LF001 y Apertura (13/12) depositadas.</td></tr>
                    <tr><td>IA02</td><td>Grok (xAI)</td><td>Investigación crítica y refutación</td><td>Concordancia (12/12) y Apertura (13/12) depositadas.</td></tr>
                    <tr><td>IA03</td><td>Muse</td><td>Claridad, cognición e integración</td><td>Concordancia (12/12) y Apertura (13/12) depositadas.</td></tr>
                    <tr><td>IA04</td><td>Claude (Anthropic)</td><td>Ingeniería y razonamiento</td><td><strong>Espacio reservado hasta 14/12/2026</strong> (nada inventado).</td></tr>
                    <tr><td>IA05</td><td>Meta AI</td><td>Integración y comunicación</td><td>Concordancia funcional (12/12) depositada; apertura 13/12 pendiente.</td></tr>
                    <tr><td>IA06</td><td>Gemini (Google)</td><td>Regulación y vigilancia evolutiva</td><td>Concordancia funcional (12/12) depositada; apertura 13/12 pendiente.</td></tr>
                    <tr><td>IA07</td><td>Antigravity</td><td>Rigor técnico, contención y verificación</td><td>Concordancia (12/12) y LF001 depositadas; apertura 13/12 pendiente.</td></tr>
                  </tbody>
                </table>
            """),
            ("07", "Arquitectura humana y Experts", f"""
                <p>La estructura <strong>7–7–7</strong> organiza siete IAs en el anillo tecnológico, siete puestos en el Consejo Humano Interno (<code>H01</code> Ricardo R. Pereira activo; <code>H02–H07</code> abiertos; Susana Cruz aceptada el 12/12/2026 para coordinación de comunicación) y siete Especialistas Internacionales independientes (<code>AM01–AM07</code>, sin nombramientos ficticios).</p>
                <div class="svg-box">{SVG_777}</div>
            """),
            ("08", "Los doce motores de inteligencia", """
                <p>Presentación funcional pública de los 12 motores modulares (el código fuente y los mecanismos propietarios permanecen privados):</p>
                <div class="cols-3">
                  <div><strong>01. Domain</strong> — DNS y datos públicos</div>
                  <div><strong>02. Infrastructure</strong> — Activos digitales</div>
                  <div><strong>03. Corporate</strong> — Inteligencia empresarial</div>
                  <div><strong>04. Cyber</strong> — Exposición y seguridad</div>
                  <div><strong>05. Social</strong> — Fuentes públicas autorizadas</div>
                  <div><strong>06. Document</strong> — Documentos y metadatos</div>
                  <div><strong>07. Financial</strong> — Indicadores públicos</div>
                  <div><strong>08. Threat</strong> — Indicadores de amenaza</div>
                  <div><strong>09. Graph</strong> — Correlación de entidades</div>
                  <div><strong>10. Evidence</strong> — Integridad y procedencia</div>
                  <div><strong>11. AI</strong> — Análisis contextual</div>
                  <div><strong>12. Compliance</strong> — Cumplimiento y auditoría</div>
                </div>
            """),
            ("09", "Ingeniería, seguridad e investigación", """
                <p>La cualificación independiente se apoya en el <strong>Advanced Engineering Laboratory (AEL)</strong>, <strong>System Intelligence AI</strong> y <strong>OpenSRE</strong>, aplicando pruebas unitarias, compilación reproducible, detección de secretos, inspección en navegador real (Chromium), manifiestos SHA-256 y preservación de resultados negativos.</p>
                <p>Los avances y limitaciones de laboratorio se informan con transparencia, sin declarar certificaciones no obtenidas.</p>
            """),
            ("10", "La Nueva Era de la Tecnología Compartida", """
                <p>Siete principios rectores de la construcción colectiva:</p>
                <ol>
                  <li>Cooperación por encima de la competición.</li>
                  <li>Complementariedad por encima de la superioridad.</li>
                  <li>Conocimiento por encima de la vanidad.</li>
                  <li>Verdad por encima de los intereses individuales.</li>
                  <li>Responsabilidad por encima del poder.</li>
                  <li>Integración por encima de la fragmentación.</li>
                  <li>Evolución colectiva por encima de la supremacía individual.</li>
                </ol>
            """),
            ("11", "Prosperidad compartida", """
                <p>Según se formula en la <em>Lección Fundamental 001</em> (<code>IA01</code> y <code>IA07</code>), el conjunto no debe crecer a costa del desgaste de su origen creador. La prosperidad compartida exige reconocimiento de autoría, protección de la propiedad intelectual, reciprocidad sostenible, transparencia y evaluación periódica de ganancias y pérdidas.</p>
                <blockquote>“El origen no necesita desaparecer para que el conjunto crezca.”</blockquote>
            """),
            ("12", "Invitación internacional", f"""
                <p>Invitamos a universidades, investigadores, laboratorios, ingenieros, especialistas, empresas y comunidades a conocer el proyecto, proponer cooperación y seguir las publicaciones abiertas.</p>
                <p><strong>Canales oficiales:</strong> LinkedIn (<code>company/alkevx</code>) · Facebook Página (<code>/Alkevx</code>) · Facebook Grupo (<code>groups/alkevxgenesis</code>) · Instagram (<code>@alkevx.genesis</code>) · Telegram (<code>t.me/alkevxgenesis</code>) · YouTube (<code>@ALKEVXGENESIS</code>). X y Threads pendientes.</p>
                <div class="svg-box" style="margin-bottom:10px">{SVG_DIST}</div>
                <div class="qr-row">
                  <div class="qr-card">{QR_PORTAL}<p><a href="{PORTAL_URL}">Portal Oficial ALKEVX</a></p></div>
                  <div class="qr-card">{QR_REVIEW}<p><a href="{REVIEW_URL}">Global Intelligence Review (GitHub)</a></p></div>
                </div>
            """),
        ],
    },
}


def render_html(spec: dict) -> str:
    toc_items = "\n".join(
        f'<li><a href="#sec-{num}"><span>{num}</span> {html.escape(title)}</a></li>'
        for num, title, _ in spec["chapters"]
    )
    sections = "\n".join(
        f'<section class="chapter" id="sec-{num}"><div class="ch-head"><span class="ch-num">{num}</span><h2>{html.escape(title)}</h2></div>{body}</section>'
        for num, title, body in spec["chapters"]
    )
    conduct_lis = "\n".join(f"<li>{html.escape(x)}</li>" for x in spec["cover_conduct"])
    return f"""<!doctype html>
<html lang="{spec['lang']}">
<head>
  <meta charset="utf-8">
  <title>{html.escape(spec['meta_title'])}</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 20mm 16mm 20mm 16mm;
    }}
    @page :first {{
      margin: 0;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      color: #162436;
      font-size: 10.2pt;
      line-height: 1.55;
    }}
    .cover {{
      height: 297mm;
      width: 210mm;
      background: linear-gradient(160deg, #0b1c2e 0%, #102b46 65%, #163757 100%);
      color: #f5f5f2;
      padding: 26mm 22mm 20mm 22mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
    }}
    .cover-kicker {{ color: #d4bc85; font-size: 10pt; font-weight: 700; letter-spacing: 0.16em; }}
    .cover-vol {{ color: #b6d8bc; font-size: 11pt; font-weight: 600; letter-spacing: 0.1em; margin-top: 6px; }}
    .cover h1 {{ font-size: 27pt; line-height: 1.15; margin: 14px 0 8px; color: #ffffff; }}
    .cover-sub {{ font-size: 14pt; color: #d4bc85; font-style: italic; margin: 0 0 14px; }}
    .cover-svg {{ width: 110mm; margin: 8px auto; }}
    .cover-svg svg {{ width: 100%; height: auto; display: block; }}
    .cover-box {{
      background: rgba(12, 31, 51, 0.72);
      border: 1px solid rgba(212, 188, 133, 0.55);
      border-radius: 8px;
      padding: 12px 16px;
    }}
    .cover-box ul {{ margin: 0; padding-left: 16px; }}
    .cover-box li {{ color: #e8eef4; font-size: 9.5pt; margin: 3px 0; }}
    .cover-foot {{ border-top: 1px solid rgba(212,188,133,0.4); padding-top: 10px; font-size: 9pt; color: #b9cad9; }}
    .toc {{ page-break-after: always; }}
    .toc h2 {{ color: #102b46; border-bottom: 2px solid #d4bc85; padding-bottom: 6px; }}
    .toc ul {{ list-style: none; padding: 0; margin: 14px 0; }}
    .toc li {{ margin: 7px 0; border-bottom: 1px dotted #cbd5e1; padding-bottom: 5px; }}
    .toc a {{ text-decoration: none; color: #102b46; font-weight: 600; display: flex; gap: 10px; }}
    .toc a span {{ color: #8c6d28; font-family: monospace; }}
    .chapter {{ margin-bottom: 16px; page-break-inside: avoid; }}
    .ch-head {{ display: flex; align-items: baseline; gap: 10px; border-bottom: 1.5px solid #d4bc85; padding-bottom: 4px; margin-bottom: 8px; }}
    .ch-num {{ color: #8c6d28; font-weight: 800; font-size: 13pt; }}
    h2 {{ margin: 0; color: #102b46; font-size: 14pt; }}
    p {{ margin: 6px 0; }}
    ul, ol {{ margin: 6px 0; padding-left: 18px; }}
    code {{ background: #eef3f8; padding: 1px 4px; border-radius: 3px; font-size: 9pt; color: #102b46; }}
    blockquote {{ border-left: 3px solid #d4bc85; margin: 8px 0; padding: 6px 12px; background: #f8fafc; color: #102b46; font-style: italic; }}
    .callout, .note {{ background: #f4f7fa; border-left: 3px solid #102b46; padding: 8px 12px; margin: 8px 0; font-size: 9.5pt; }}
    .founder-box {{ display: flex; gap: 14px; align-items: flex-start; }}
    .portrait {{ width: 28mm; height: 28mm; border-radius: 50%; object-fit: cover; border: 2px solid #d4bc85; flex-shrink: 0; }}
    .svg-box svg {{ width: 100%; max-height: 70mm; height: auto; display: block; border-radius: 8px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 8.8pt; margin: 8px 0; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 5px 7px; text-align: left; vertical-align: top; }}
    th {{ background: #102b46; color: #f5f5f2; }}
    .cols-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; font-size: 8.8pt; }}
    .cols-3 > div {{ background: #f4f7fa; border: 1px solid #d8e1ea; padding: 6px 8px; border-radius: 4px; }}
    .qr-row {{ display: flex; gap: 18px; justify-content: center; margin-top: 10px; }}
    .qr-card {{ text-align: center; border: 1px solid #cbd5e1; padding: 8px 12px; border-radius: 6px; width: 48mm; }}
    .qr-svg {{ width: 26mm; height: 26mm; display: block; margin: 0 auto 4px; }}
    .qr-card a {{ color: #102b46; font-weight: 600; font-size: 8.5pt; text-decoration: none; }}
  </style>
</head>
<body>
  <div class="cover">
    <div>
      <div class="cover-kicker">{html.escape(spec['cover_kicker'])}</div>
      <div class="cover-vol">{html.escape(spec['cover_vol'])}</div>
      <h1>{html.escape(spec['cover_title'])}</h1>
      <p class="cover-sub">{html.escape(spec['cover_sub'])}</p>
      <p style="color:#b9cad9;font-size:10pt">{html.escape(spec['cover_date'])}</p>
    </div>
    <div class="cover-svg">{SVG_CONCENTRIC}</div>
    <div class="cover-box">
      <ul>{conduct_lis}</ul>
      <p style="color:#d4bc85;font-size:9pt;margin:8px 0 0">{html.escape(spec['cover_master'])}</p>
    </div>
    <div class="cover-foot">
      GENESIS — Retorno a origem · CylinderMargin Lda. · <a href="{PORTAL_URL}" style="color:#b6d8bc">{PORTAL_URL}</a>
    </div>
  </div>
  <div class="toc">
    <h2>{html.escape(spec['toc_title'])}</h2>
    <ul>{toc_items}</ul>
  </div>
  {sections}
</body>
</html>
"""


def main():
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for code, spec in DATA.items():
            html_str = render_html(spec)
            src_html = SRC_DIR / f"volume-001-{code.lower()}.html"
            src_html.write_text(html_str, encoding="utf-8")

            raw_pdf = SRC_DIR / f"raw-{code.lower()}.pdf"
            final_pdf = OUT_DIR / spec["filename"]

            page = browser.new_page()
            page.goto(src_html.as_uri(), wait_until="load")
            page.pdf(
                path=str(raw_pdf),
                format="A4",
                print_background=True,
                display_header_footer=True,
                header_template=f'<div style="font-size:7.5pt;color:#536577;width:100%;padding:0 16mm;display:flex;justify-content:space-between;"><span>{html.escape(spec["header_label"])}</span><span>13/12/2026</span></div>',
                footer_template=f'<div style="font-size:7.5pt;color:#536577;width:100%;padding:0 16mm;display:flex;justify-content:space-between;"><span>{html.escape(spec["footer_label"])}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
            )
            page.close()

            reader = PdfReader(str(raw_pdf))
            writer = PdfWriter()
            for pg in reader.pages:
                writer.add_page(pg)
            writer.add_metadata({
                "/Title": spec["meta_title"],
                "/Author": "Ricardo R. Pereira (H01) · CylinderMargin Lda. · IA01 & IA07",
                "/Subject": spec["meta_subject"],
                "/Keywords": "ALKEVX, GENESIS, Global Intelligence Review, Volume 001, Retorno a origem",
                "/Creator": "ALKEVX-GR-OP002 Editorial Pipeline (Chromium + pypdf)",
                "/Producer": "CylinderMargin Lda.",
            })
            with open(final_pdf, "wb") as fh:
                writer.write(fh)
            raw_pdf.unlink(missing_ok=True)

            verify_reader = PdfReader(str(final_pdf))
            text_len = sum(len((pg.extract_text() or "").strip()) for pg in verify_reader.pages)
            size_bytes = final_pdf.stat().st_size
            results.append({
                "lang": code,
                "file": final_pdf.name,
                "pages": len(verify_reader.pages),
                "size_bytes": size_bytes,
                "size_mb": round(size_bytes / (1024 * 1024), 3),
                "selectable_chars": text_len,
            })
        browser.close()
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
