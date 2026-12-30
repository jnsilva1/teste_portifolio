"""Gera o cursos.js, lido pela página, a partir dos JSONs de cursos e de perfil.

Uso:  python gerar_dados.py
Rode de novo sempre que alterar um dos JSONs.
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSOS = AQUI / "cursos_rodrigo_macedo.json"
PERFIL = AQUI / "perfil_rodrigo_macedo.json"
DESTINO = AQUI / "cursos.js"

def em_js(dados):
    return json.dumps(dados, ensure_ascii=False, indent=2)


dados = json.loads(CURSOS.read_text(encoding="utf-8"))
perfil = json.loads(PERFIL.read_text(encoding="utf-8"))
DESTINO.write_text(
    f"// Gerado por gerar_dados.py. Não edite: altere {CURSOS.name} ou {PERFIL.name}.\n"
    f"const DADOS = {em_js(dados)};\n"
    f"const PERFIL = {em_js(perfil)};\n",
    encoding="utf-8",
)
print(f"{DESTINO.name} criado com o perfil e {len(dados['cursos'])} cursos.")

imagens = [perfil["foto_local"]] + [c["imagem_local"] for c in dados["cursos"]]
faltando = [imagem for imagem in imagens if not (AQUI / imagem).exists()]
if faltando:
    print(f"Imagens que faltam ({len(faltando)}): rode python baixar_capas_perfil.py")
