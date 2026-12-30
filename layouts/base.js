// Funções comuns às três opções de layout. Usa DADOS, definido em dados.js.
const { instrutor, cursos } = DADOS;

const esc = (texto) =>
    String(texto).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const num = (n) => n.toLocaleString("pt-BR");
const nota = (n) => n.toLocaleString("pt-BR", { minimumFractionDigits: 1 });

// Categorias da maior para a menor
const contagem = {};
cursos.forEach((c) => (contagem[c.categoria] = (contagem[c.categoria] || 0) + 1));
const categorias = Object.keys(contagem).sort((a, b) => contagem[b] - contagem[a]);

function coautores(curso) {
    const nomes = curso.instrutores.filter((nome) => nome !== instrutor.nome);
    return nomes.length ? `<p class="coautores">Com: ${esc(nomes.join(", "))}</p>` : "";
}

function resumo(curso) {
    const partes = [];
    if (curso.nota) partes.push(`<span class="nota">★ ${nota(curso.nota)}</span>`);
    if (curso.duracao_minutos) partes.push(`${num(Math.round(curso.duracao_minutos / 60) || 1)} h`);
    if (curso.idioma !== "Português") partes.push(esc(curso.idioma));
    return `<p class="resumo">${partes.join(" · ")}</p>`;
}

const capa = (curso) => `<img class="capa" src="../${esc(curso.imagem_local)}" alt="" width="480" height="270">`;

const link = (curso, classe = "botao") =>
    `<a class="${classe}" href="${esc(curso.url)}" target="_blank" rel="noopener" aria-label="Ver na Udemy: ${esc(curso.titulo)}">Ver na Udemy</a>`;

// Cria os botões de filtro e chama aoEscolher(categoria), com null para "Todos"
function criarFiltros(aoEscolher) {
    const elemento = document.querySelector(".filtros");
    [null, ...categorias].forEach((categoria) => {
        const botao = document.createElement("button");
        botao.type = "button";
        botao.innerHTML = `${esc(categoria ?? "Todos")} <span>${categoria ? contagem[categoria] : cursos.length}</span>`;
        botao.setAttribute("aria-pressed", String(categoria === null));
        botao.addEventListener("click", () => {
            elemento.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === botao)));
            aoEscolher(categoria);
        });
        elemento.append(botao);
    });
}

// Lista de cursos com filtro e botão "Mostrar mais"
function criarLista(passo, cartao) {
    const lista = document.querySelector(".lista");
    const mais = document.querySelector(".mais");
    let categoria = null;
    let limite = passo;
    const mostrar = () => {
        const visiveis = cursos.filter((c) => !categoria || c.categoria === categoria);
        lista.innerHTML = visiveis.slice(0, limite).map(cartao).join("");
        mais.hidden = visiveis.length <= limite;
        mais.textContent = `Mostrar mais (${visiveis.length - limite} restantes)`;
    };
    criarFiltros((nova) => {
        categoria = nova;
        limite = passo;
        mostrar();
    });
    mais.addEventListener("click", () => {
        limite += passo;
        mostrar();
    });
    mostrar();
}

document.querySelectorAll("[data-info]").forEach((el) => {
    const valor = instrutor[el.dataset.info];
    el.textContent = el.dataset.info === "nota" ? nota(valor) : num(valor);
});
document.querySelectorAll("[data-perfil]").forEach((a) => {
    a.href = instrutor.perfil;
    a.target = "_blank";
    a.rel = "noopener";
});
