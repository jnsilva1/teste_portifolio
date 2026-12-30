# CLAUDE.md

Este arquivo orienta o Claude Code (claude.ai/code) ao trabalhar com o código deste repositório.

## Projeto

Página estática de portfólio, em pt-BR, dos cursos de Rodrigo Macedo na Udemy. HTML, CSS e JavaScript puros: sem framework, dependências, build, linter ou testes. Textos da página, classes CSS, identificadores JS, comentários e documentação são em português.

## Comandos

- Ver a página: abrir o `index.html` diretamente no navegador.
- Depois de adicionar, alterar ou remover um curso no JSON: use a skill `atualizar-cursos`, que sincroniza os outros arquivos, baixa as capas e gera o `cursos.js`.
- Só gerar os dados da página de novo, depois de alterar um dos JSONs: `python gerar_dados.py`.
- Baixar as capas para `capas/` e a foto para `perfil/`: `python baixar_capas_perfil.py`. Ele faz tudo o que o `baixar_capas.py`, mais antigo, faz. O script pula arquivos que já existem; para tentar de novo as que falharam, basta rodá-lo outra vez.

Os scripts usam só a biblioteca padrão. O Python está em `D:\programs\Python`. Se o terminal disser que ele não foi encontrado, use o PowerShell e recarregue o PATH do registro antes: `$env:Path = [Environment]::GetEnvironmentVariable('Path','User') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine')`.

## Arquitetura

**Fluxo dos dados:** `cursos_rodrigo_macedo.json` e `perfil_rodrigo_macedo.json` (fontes) → `gerar_dados.py` → `cursos.js` (gerado, define `DADOS` e `PERFIL`) → `script.js` (monta filtros, cartões, seção Sobre e links de contato).

- O `cursos.js` existe porque a página é aberta via `file://`, onde os navegadores bloqueiam o `fetch()` dos JSONs. Não o edite à mão.
- No `index.html`, `cursos.js` deve vir antes de `script.js`.
- `selo` e `pre_requisitos` podem ser nulos. `instrutores` inclui Rodrigo Macedo, sem posição fixa; os demais são os coautores.
- As estatísticas aparecem nos dois JSONs (`instrutor` e `estatisticas`); a página usa as do perfil. Ao atualizar, mude os dois (a skill cuida só do `total_cursos`).
- Um link novo em `links`, no perfil, só aparece se também estiver em `NOMES_DOS_LINKS`, no `script.js`.
- Preços, notas e números de alunos são um retrato da data em `coletado_em`.
- `imagem_local`, no JSON, deve bater com os nomes de arquivo da lista `CAPAS` em `baixar_capas.py` e `baixar_capas_perfil.py`; a skill mantém os três iguais.

**Lista de cursos.** Filtrar ou clicar em "Mostrar mais" recria os cartões a partir de `categoriaAtual` e `limite`. Textos do JSON entram via `innerHTML`, então devem passar por `escapar()`.

**Estilo.** Cores e altura do menu fixo são variáveis em `:root`.

**`layouts/`** guarda as três propostas de layout (HTML e PNG). A opção 1, "Catálogo", foi a escolhida; a página principal não depende dessa pasta.

## Decisões do usuário

- Visual claro com destaques em roxo, no layout em grade da opção 1.
- Cartões com categoria, capa e coautores, e filtro por categoria.
- As informações do `perfil_rodrigo_macedo.json` fazem parte da página, inclusive os links das redes em Contato (antes, só a Udemy).
