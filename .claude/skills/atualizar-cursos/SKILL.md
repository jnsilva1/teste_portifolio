---
name: atualizar-cursos
description: Propaga para o portfólio as mudanças feitas em cursos_rodrigo_macedo.json (listas de capas dos scripts baixar_capas, imagens, cursos.js e totais), para que apareçam no index.html. Use sempre que um curso da Udemy for adicionado, alterado ou removido, quando o usuário pedir para atualizar, sincronizar ou incluir cursos no portfólio, ou quando disser que um curso novo não aparece na página.
---

# Atualizar cursos

O `cursos_rodrigo_macedo.json` é a única fonte dos cursos. O script desta skill leva as mudanças dele para os outros arquivos:

| Arquivo | O que muda |
|---|---|
| `cursos_rodrigo_macedo.json` | Preenche `ordem` e `imagem_local`, se faltarem, e ajusta `total_cursos` |
| `perfil_rodrigo_macedo.json` | Ajusta `total_cursos` |
| `baixar_capas.py` e `baixar_capas_perfil.py` | Refaz a lista `CAPAS` |
| `capas/` | Baixa as capas que faltam |
| `cursos.js` | É gerado de novo pelo `gerar_dados.py` |

O `index.html` não precisa ser editado: ele monta cartões, filtros e números a partir do `cursos.js`. Não escreva cursos direto no HTML nem edite o `cursos.js` à mão.

## Passos

1. **Confira o JSON.** Se o usuário já adicionou o curso, siga para o passo 2. Se passou os dados na conversa, acrescente o curso ao fim da lista `cursos`, com os mesmos campos dos demais. Não invente dados: se faltar algo obrigatório, pergunte.
   - Obrigatórios: `titulo`, `url`, `imagem`, `descricao`, `categoria`, `instrutores`, `idioma`, `duracao_minutos`.
   - Podem ser `null`: `nota` (curso ainda sem avaliação), `selo`, `pre_requisitos`.
   - `imagem` começa com `https://img-c.udemycdn.com/course/480x270/`.
   - Prefira uma categoria existente. Uma categoria nova cria um botão de filtro.

2. **Rode o script** pelo PowerShell, na raiz do projeto. Recarregar o PATH é necessário para encontrar o Python:

   ```powershell
   $env:Path = [Environment]::GetEnvironmentVariable('Path','User') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine'); $env:PYTHONUTF8 = '1'; python .claude/skills/atualizar-cursos/scripts/atualizar_cursos.py; "exit: $LASTEXITCODE"
   ```

   Para só conferir, sem alterar nada, acrescente `--conferir`.

3. **Trate o resultado.**
   - `ERRO`: nada foi alterado. Corrija o JSON (ou peça o dado que falta) e rode de novo.
   - `AVISO`: a atualização seguiu. Avalie cada um e conte ao usuário os que pedem decisão, como uma categoria nova. Não apague capas sem confirmar.
   - Falha ao baixar uma capa: rode de novo. Se persistir, confira o endereço em `imagem`. A página funciona sem a capa, com um fundo roxo no lugar.

4. **Informe o resultado** em português: cursos adicionados, alterados ou removidos, total atual e avisos pendentes. Lembre de atualizar a página com F5. Um curso no fim da lista só aparece depois de "Mostrar mais" ou pelo filtro da categoria; para aparecer antes, ele precisa subir na lista do JSON, que é a ordem de exibição.
