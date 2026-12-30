"""Propaga o cursos_rodrigo_macedo.json para os outros arquivos do portfólio.

Uso:  python atualizar_cursos.py [--conferir]
Com --conferir, só mostra o que mudaria, sem alterar nada.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
CURSOS = RAIZ / "cursos_rodrigo_macedo.json"
PERFIL = RAIZ / "perfil_rodrigo_macedo.json"
SCRIPTS_DE_CAPAS = [RAIZ / "baixar_capas.py", RAIZ / "baixar_capas_perfil.py"]

BASE_IMAGEM = "https://img-c.udemycdn.com/course/480x270/"
OBRIGATORIOS = {
    "titulo": str,
    "url": str,
    "imagem": str,
    "descricao": str,
    "categoria": str,
    "instrutores": list,
    "idioma": str,
    "duracao_minutos": (int, float),
}
RE_URL = re.compile(r"https://www\.udemy\.com/course/([\w-]+)/?")
RE_IMAGEM = re.compile(re.escape(BASE_IMAGEM) + r"([\w-]+\.jpg)")
RE_CAPA = re.compile(r"capas/([\w-]+\.jpg)")
RE_LISTA = re.compile(r"CAPAS = \[\n(.*?)^\]", re.S | re.M)
RE_ITEM = re.compile(r'\("([^"]+)", "([^"]+)"\)')


def ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return arquivo.read()


def gravar(caminho, texto):
    with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
        arquivo.write(texto)


def validar(cursos, instrutor):
    """Devolve a lista de erros que impedem a atualização."""
    erros = []
    urls, capas = {}, {}
    for posicao, curso in enumerate(cursos, 1):
        nome = f"curso {posicao} ({curso.get('titulo') or 'sem título'})"
        for campo, tipo in OBRIGATORIOS.items():
            valor = curso.get(campo)
            if not valor or isinstance(valor, bool) or not isinstance(valor, tipo):
                erros.append(f"{nome}: '{campo}' está faltando ou é inválido")
        nota = curso.get("nota")
        if nota is not None and (isinstance(nota, bool) or not isinstance(nota, (int, float))):
            erros.append(f"{nome}: 'nota' deve ser um número ou null")

        url = RE_URL.fullmatch(str(curso.get("url")))
        if curso.get("url") and not url:
            erros.append(f"{nome}: 'url' deve ser https://www.udemy.com/course/nome-do-curso/")
        if curso.get("imagem") and not RE_IMAGEM.fullmatch(str(curso["imagem"])):
            erros.append(f"{nome}: 'imagem' deve começar com {BASE_IMAGEM} e terminar em .jpg")
        if curso.get("imagem_local") and not RE_CAPA.fullmatch(str(curso["imagem_local"])):
            erros.append(f"{nome}: 'imagem_local' deve ser capas/nome.jpg")
        if isinstance(curso.get("instrutores"), list) and instrutor not in curso["instrutores"]:
            erros.append(f"{nome}: {instrutor} não está em 'instrutores'")

        for valor, vistos, campo in (
            (url and url[1], urls, "url"),
            (curso.get("imagem_local"), capas, "imagem_local"),
        ):
            if valor and valor in vistos:
                erros.append(f"{nome}: '{campo}' repetido, igual ao do curso {vistos[valor]}")
            elif valor:
                vistos[valor] = posicao
    return erros


def completar(cursos):
    """Numera os cursos pela posição e cria o nome da capa de quem não tem."""
    usadas = {c["imagem_local"] for c in cursos if c.get("imagem_local")}
    for posicao, curso in enumerate(cursos, 1):
        curso["ordem"] = posicao
        if not curso.get("imagem_local"):
            slug = RE_URL.fullmatch(curso["url"])[1]
            capa = f"capas/{posicao:02d}-{slug}.jpg"
            if capa in usadas:
                capa = f"capas/{slug}.jpg"
            curso["imagem_local"] = capa
            usadas.add(capa)


def atualizar_total(texto, total):
    return re.sub(r'("total_cursos":\s*)\d+', rf"\g<1>{total}", texto)


def main():
    conferir = "--conferir" in sys.argv[1:]
    texto_cursos = ler(CURSOS)
    try:
        dados = json.loads(texto_cursos)
    except json.JSONDecodeError as erro:
        sys.exit(f"ERRO: {CURSOS.name} não é um JSON válido: {erro}")
    cursos = dados["cursos"]

    erros = validar(cursos, dados["instrutor"]["nome"])
    if erros:
        print("\n".join(f"ERRO: {erro}" for erro in erros))
        sys.exit("Nada foi alterado.")

    # Listas de capas dos scripts
    novos = {}
    antigas = {}
    textos = {script: ler(script).replace("\r\n", "\n") for script in SCRIPTS_DE_CAPAS if script.exists()}
    for script, texto in textos.items():
        lista = RE_LISTA.search(texto)
        if not lista:
            sys.exit(f"ERRO: não encontrei a lista CAPAS em {script.name}. Nada foi alterado.")
        antigas.update(RE_ITEM.findall(lista[1]))

    antes = json.dumps(dados)
    completar(cursos)
    dados["instrutor"]["total_cursos"] = len(cursos)
    if json.dumps(dados) != antes:
        novos[CURSOS] = json.dumps(dados, ensure_ascii=False, indent=2) + "\n"

    capas = {c["imagem_local"][len("capas/"):]: c["imagem"][len(BASE_IMAGEM):] for c in cursos}
    itens = "".join(f'    ("{nome}", "{origem}"),\n' for nome, origem in capas.items())
    for script, texto in textos.items():
        novo = RE_LISTA.sub(lambda _: f"CAPAS = [\n{itens}]", texto, count=1)
        novo = re.sub(r"capas dos \d+ cursos", f"capas dos {len(cursos)} cursos", novo, count=1)
        if novo != texto:
            novos[script] = novo

    texto_perfil = ler(PERFIL)
    novo_perfil = atualizar_total(texto_perfil, len(cursos))
    if novo_perfil != texto_perfil:
        novos[PERFIL] = novo_perfil

    # Relatório
    titulos = {c["imagem_local"][len("capas/"):]: c["titulo"] for c in cursos}
    for nome in capas.keys() - antigas.keys():
        print(f"NOVO: {titulos[nome]}")
    for nome in antigas.keys() - capas.keys():
        print(f"REMOVIDO: {nome}")
        if (RAIZ / "capas" / nome).exists():
            print(f"AVISO: capas/{nome} não é mais usada por nenhum curso")
    for nome in capas.keys() & antigas.keys():
        if capas[nome] != antigas[nome] and (RAIZ / "capas" / nome).exists():
            print(f"AVISO: a capa de '{titulos[nome]}' mudou na Udemy; para baixar a nova, "
                  f"apague capas/{nome} e rode de novo")

    contagem = {}
    for curso in cursos:
        contagem.setdefault(curso["categoria"], []).append(curso["imagem_local"][len("capas/"):])
    for categoria, nomes in contagem.items():
        if all(nome not in antigas for nome in nomes):
            print(f"AVISO: categoria nova: '{categoria}' (cria um botão de filtro)")

    for caminho in novos:
        print(f"{'MUDARIA' if conferir else 'ATUALIZADO'}: {caminho.name}")
    if conferir:
        faltam = sum(not (RAIZ / c["imagem_local"]).exists() for c in cursos)
        print(f"{len(cursos)} cursos, {faltam} capas para baixar. Nada foi alterado.")
        return

    for caminho, texto in novos.items():
        gravar(caminho, texto)

    # A página deve ser atualizada mesmo que alguma capa falhe
    sys.stdout.flush()
    baixar = RAIZ / "baixar_capas_perfil.py"
    saida = subprocess.run([sys.executable, str(baixar)], cwd=RAIZ, capture_output=True, text=True)
    for linha in (saida.stdout + saida.stderr).splitlines():
        if linha.strip() and "ja existe" not in linha:
            print(linha)
    sys.stdout.flush()
    gerar = subprocess.run([sys.executable, str(RAIZ / "gerar_dados.py")], cwd=RAIZ)
    print(f"Total: {len(cursos)} cursos.")
    sys.exit(saida.returncode or gerar.returncode)


if __name__ == "__main__":
    main()
