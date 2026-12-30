"""Baixa as capas dos 56 cursos e a foto de perfil de Rodrigo Macedo na Udemy.

Uso:  python baixar_capas.py
Requer apenas Python 3.8+ (nenhum pacote extra).

As capas vao para a pasta "capas" e a foto para a pasta "perfil", ao lado deste
script. Se o arquivo
"Cursos Rodrigo Macedo Udemy.html" estiver na mesma pasta, o script tambem cria
uma copia "offline" dele, que usa as imagens baixadas.
"""
import sys
import time
import urllib.request
from pathlib import Path

BASE = "https://img-c.udemycdn.com/course/480x270/"
AQUI = Path(__file__).resolve().parent
PASTA = AQUI / "capas"
FOTO_URL = "https://img-c.udemycdn.com/user/200_H/11488238_7b17_6.jpg"
FOTO = AQUI / "perfil" / "rodrigo-macedo.jpg"
HTML = AQUI / "Cursos Rodrigo Macedo Udemy.html"
HTML_OFFLINE = AQUI / "Cursos Rodrigo Macedo Udemy offline.html"

# (nome do arquivo salvo, nome da imagem na Udemy)
CAPAS = [
    ("01-formacao-desenvolvedor-ia-com-agentes-claude-code-e-codex.jpg", "6930061_89a4_5.jpg"),
    ("02-formacao-engenheiro-de-ia-generativa-ia-na-pratica.jpg", "6783577_640f_6.jpg"),
    ("03-automacao-e-criacao-de-agentes-de-ia-com-n8n-n8n-completo.jpg", "6516883_936d_3.jpg"),
    ("04-desenvolvimento-de-agentes-de-ia-do-zero-ao-avancado.jpg", "6450637_d1fe_4.jpg"),
    ("05-agent-harness-coding-agentes-ia.jpg", "7316685_4203.jpg"),
    ("06-analise-de-dados-com-python-e-pandas.jpg", "6369537_343d_5.jpg"),
    ("07-python-desenvolvedor-do-zero-ao-avancado-projetos-praticos.jpg", "6066227_067e_5.jpg"),
    ("08-ollama-lm-studio-hugging-face-llm-local-ia.jpg", "7227655_f9ca_3.jpg"),
    ("09-langgraph-crie-agentes-de-ia-e-apps-com-llms.jpg", "6586827_3aab_6.jpg"),
    ("10-formacao-desenvolvedor-ia-full-stack-lovable-n8n-supabase.jpg", "6814103_40fb_3.jpg"),
    ("11-llm-local-ollama-lm-studio-hugging-face.jpg", "7255323_3c24_4.jpg"),
    ("12-tecnicas-de-invasao-com-kali-linux.jpg", "4805220_16da_5.jpg"),
    ("13-ollama-lokale-llm-hugging-face-rag-python.jpg", "7340511_d1e3_3.jpg"),
    ("14-openai-dots.jpg", "7359895_434f.jpg"),
    ("15-aprenda-python-do-zero-criando-projetos-de-ia-generativa.jpg", "6700905_c649_3.jpg"),
    ("16-crie-com-claude-sites-3d-slides-videos.jpg", "7501039_cb38_2.jpg"),
    ("17-opencode-agente-de-codigo.jpg", "7340503_f62a.jpg"),
    ("18-spec-driven-development-openspec-opencode.jpg", "7349275_73f9_2.jpg"),
    ("19-langchain-desenvolva-agentes-e-aplicacoes-ia-com-llms.jpg", "6380351_2461_3.jpg"),
    ("20-spec-driven-development-sdd-na-pratica-com-claude-code.jpg", "7305781_7f17_4.jpg"),
    ("21-n8n-automacao-facil-e-rapida-de-whatsapp-e-telegram-com-n8n.jpg", "6677569_ddd6_3.jpg"),
    ("22-ia-generativa-e-ciberseguranca-riscos-ataques-e-defesa.jpg", "7035657_99cf.jpg"),
    ("23-crewai-crie-sistemas-multi-agents-do-zero-ao-avancado.jpg", "6557675_03b7_4.jpg"),
    ("24-aprenda-rapido-automacao-e-vibe-coding-com-n8n-e-lovable.jpg", "6718925_e788_3.jpg"),
    ("25-ia-generativa-chatgpt-para-analistas-de-soc.jpg", "7294657_0648.jpg"),
    ("26-dominando-cursor-ai-chat-agents-mcp-llm.jpg", "6531167_af91_5.jpg"),
    ("27-ollama-local-llm-hugging-face-rag-python.jpg", "7309981_ce5c_3.jpg"),
    ("28-python-do-zero-a-automacao-com-n8n.jpg", "6486511_a9ba_5.jpg"),
    ("29-desenvolvimento-web-com-flask.jpg", "4641184_ab7b_5.jpg"),
    ("30-mcp-rapido-e-pratico-tudo-que-voce-precisa-saber-em-1-dia.jpg", "6541035_7669_4.jpg"),
    ("31-dominando-o-deepseek.jpg", "6434525_e580_3.jpg"),
    ("32-ollama-llm-local-hugging-face-rag-python.jpg", "7340509_59b2_5.jpg"),
    ("33-gemini-pratico-crie-apps-jogos-videos-com-canvas-e-veo-3.jpg", "6635533_92f4_4.jpg"),
    ("34-python-ia-aplicacoes-em-visao-computacional.jpg", "6117511_e72c_3.jpg"),
    ("35-llamaindex-crie-agentes-de-ia-e-apps-com-llms.jpg", "6528253_5612_6.jpg"),
    ("36-n8n-rapido-e-pratico.jpg", "6897875_230a_5.jpg"),
    ("37-codex-programacao-assistida-por-ia.jpg", "7165529_3577.jpg"),
    ("38-desenvolvendo-dashboards-em-python.jpg", "5389410_f9fe_2.jpg"),
    ("39-governanca-de-ia-generativa-nas-organizacoes.jpg", "6972113_edcc.jpg"),
    ("40-governanca-de-dados-fundamentos-e-praticas.jpg", "6972121_e23d_2.jpg"),
    ("41-jev-typesafe-o-modelo-de-decisao-para-seus-llms.jpg", "7350813_2be1_4.jpg"),
    ("42-dominando-o-vertex-ai.jpg", "6897871_b6a2_3.jpg"),
    ("43-flask-bootcamp-crie-aplicacoes-do-zero-com-o-flask.jpg", "5245160_e4d5.jpg"),
    ("44-fala-a-minha-lingua-negociacao-entre-areas-com-ia.jpg", "7286857_8f9f.jpg"),
    ("45-responsible-ai-e-ai-ethics-ia-etica-para-negocios-e-sociedade.jpg", "7036993_eef2.jpg"),
    ("46-clawdbot-configure-seu-agente-de-ia-gratis-em-1-hora.jpg", "7029815_a62b_2.jpg"),
    ("47-gestao-de-forca-de-trabalho-hibrida-humanos-e-agentes-de-ia.jpg", "7080359_c89d_2.jpg"),
    ("48-seguranca-digital-na-pratica-proteja-se-de-golpes.jpg", "7340507_b523_2.jpg"),
    ("49-datadog-do-zero-observabilidade-e-monitoramento.jpg", "7434667_cf5a.jpg"),
    ("50-kiro-aws.jpg", "7434673_2212.jpg"),
    ("51-agentes-de-ia.jpg", "6465285_0acc_3.jpg"),
    ("52-go-golang-desenvolvedor-do-zero-ao-avancado.jpg", "6483045_9bc0_4.jpg"),
    ("53-guia-pratico-do-nomade-digital-trabalho-e-viagens.jpg", "6964205_2260.jpg"),
    ("54-mcp-rapido.jpg", "6575485_9f44.jpg"),
    ("55-kestra-e-python-rapido-automacao-na-pratica.jpg", "6767235_ebf5_3.jpg"),
    ("56-ia-generativa-para-negocios-e-lideres-executivos.jpg", "6949949_a5b4_3.jpg"),
]


def baixar(url, destino, tentativas=3):
    for n in range(1, tentativas + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                dados = r.read()
            if not dados.startswith(b"\xff\xd8"):
                raise ValueError("a resposta nao e uma imagem JPEG")
            destino.write_bytes(dados)
            return None
        except Exception as erro:
            ultimo = erro
            if n < tentativas:
                time.sleep(2 * n)
    return ultimo


def main():
    PASTA.mkdir(exist_ok=True)
    falhas = []
    for i, (nome, origem) in enumerate(CAPAS, 1):
        destino = PASTA / nome
        if destino.exists():
            print(f"[{i}/{len(CAPAS)}] ja existe  {nome}")
            continue
        erro = baixar(BASE + origem, destino)
        if erro:
            falhas.append(nome)
            print(f"[{i}/{len(CAPAS)}] FALHOU     {nome}: {erro}")
        else:
            print(f"[{i}/{len(CAPAS)}] ok         {nome}")
        time.sleep(0.3)  # pausa para nao sobrecarregar o servidor

    print(f"\n{len(CAPAS) - len(falhas)} de {len(CAPAS)} capas em: {PASTA}")

    FOTO.parent.mkdir(exist_ok=True)
    erro = None if FOTO.exists() else baixar(FOTO_URL, FOTO)
    if erro:
        falhas.append(FOTO.name)
        print(f"Foto de perfil FALHOU: {erro}")
    else:
        print(f"Foto de perfil em: {FOTO}")

    if HTML.exists():
        antigo = BASE + "${d.g}.jpg"
        novo = "capas/${String(d.n).padStart(2,'0')}-${d.u}.jpg"
        texto = HTML.read_text(encoding="utf-8")
        if antigo in texto:
            HTML_OFFLINE.write_text(texto.replace(antigo, novo), encoding="utf-8")
            print(f"Catalogo offline criado: {HTML_OFFLINE.name}")
        else:
            print("Catalogo encontrado, mas em formato diferente; copia offline nao criada.")

    if falhas:
        print("Rode o script de novo para tentar as que falharam.")
        sys.exit(1)


if __name__ == "__main__":
    main()
