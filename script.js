// Monta a página com DADOS e PERFIL, definidos em cursos.js (gerado por gerar_dados.py).
const { instrutor, cursos } = DADOS;
const CURSOS_POR_VEZ = 9;

const filtros = document.querySelector(".filtros");
const grade = document.querySelector(".grade-cursos");
const botaoMais = document.querySelector(".mais");

let categoriaAtual = null; // null = todas
let limite = CURSOS_POR_VEZ;

const formatarNumero = (n) => n.toLocaleString("pt-BR");
const formatarNota = (n) => n.toLocaleString("pt-BR", { minimumFractionDigits: 1 });
const escapar = (texto) =>
    String(texto).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

// Cartões

function criarCoautores(curso) {
    const nomes = curso.instrutores.filter((nome) => nome !== instrutor.nome);
    return nomes.length ? `<p class="coautores">Com: ${escapar(nomes.join(", "))}</p>` : "";
}

function criarResumo(curso) {
    const horas = Math.max(1, Math.round(curso.duracao_minutos / 60));
    const partes = [`${horas} h`];
    if (curso.nota) partes.unshift(`<span class="nota">★ ${formatarNota(curso.nota)}</span>`);
    if (curso.idioma !== "Português") partes.push(escapar(curso.idioma));
    return `<p class="resumo">${partes.join(" · ")}</p>`;
}

function criarCartao(curso) {
    const titulo = escapar(curso.titulo);
    return `
        <article>
            <img class="capa" src="${escapar(curso.imagem_local)}" alt="" width="480" height="270" loading="lazy">
            <div class="curso-conteudo">
                <p class="categoria">${escapar(curso.categoria)}</p>
                <h3>${titulo}</h3>
                <p class="descricao">${escapar(curso.descricao)}</p>
                ${criarCoautores(curso)}
                ${criarResumo(curso)}
                <a class="botao" href="${escapar(curso.url)}" target="_blank" rel="noopener" aria-label="Ver na Udemy: ${titulo}">Ver na Udemy</a>
            </div>
        </article>`;
}

function mostrarCursos() {
    const visiveis = cursos.filter((curso) => !categoriaAtual || curso.categoria === categoriaAtual);
    grade.innerHTML = visiveis.slice(0, limite).map(criarCartao).join("");
    botaoMais.hidden = visiveis.length <= limite;
    botaoMais.textContent = `Mostrar mais (${visiveis.length - limite} restantes)`;
}

// Filtros

function criarFiltro(texto, categoria, quantidade) {
    const botao = document.createElement("button");
    botao.type = "button";
    botao.innerHTML = `${escapar(texto)} <span>${quantidade}</span>`;
    botao.setAttribute("aria-pressed", String(categoria === null));
    botao.addEventListener("click", () => {
        categoriaAtual = categoria;
        limite = CURSOS_POR_VEZ;
        filtros.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === botao)));
        mostrarCursos();
    });
    filtros.append(botao);
}

const contagem = {};
cursos.forEach(({ categoria }) => (contagem[categoria] = (contagem[categoria] || 0) + 1));

criarFiltro("Todos", null, cursos.length);
Object.keys(contagem)
    .sort((a, b) => contagem[b] - contagem[a])
    .forEach((categoria) => criarFiltro(categoria, categoria, contagem[categoria]));

botaoMais.addEventListener("click", () => {
    const primeiroNovo = limite;
    limite += CURSOS_POR_VEZ;
    mostrarCursos();
    // Leva o foco ao primeiro curso novo, para quem navega pelo teclado
    grade.children[primeiroNovo].querySelector("a").focus({ preventScroll: true });
});

// Perfil

const NOMES_DOS_LINKS = {
    linkedin: "LinkedIn",
    youtube: "YouTube",
    instagram: "Instagram",
    site_pessoal: "Site pessoal",
};

document.querySelectorAll("[data-perfil]").forEach((elemento) => {
    elemento.textContent = PERFIL[elemento.dataset.perfil];
});

document.querySelectorAll("[data-estatistica]").forEach((elemento) => {
    const campo = elemento.dataset.estatistica;
    const valor = PERFIL.estatisticas[campo];
    elemento.textContent = campo === "nota" ? formatarNota(valor) : formatarNumero(valor);
});

document.querySelector(".foto").src = PERFIL.foto_local;

document.querySelector(".habilidades").innerHTML = PERFIL.habilidades
    .map((habilidade) => `<li>${escapar(habilidade)}</li>`)
    .join("");

document.querySelector(".areas").innerHTML = PERFIL.areas_de_ensino
    .map(({ area, ferramentas }) => `<li><h4>${escapar(area)}</h4><p>${escapar(ferramentas.join(", "))}</p></li>`)
    .join("");

// O link da Udemy já está no HTML; os demais entram depois dele
document.querySelector(".links").insertAdjacentHTML(
    "beforeend",
    Object.entries(NOMES_DOS_LINKS)
        .filter(([chave]) => PERFIL.links[chave])
        .map(([chave, nome]) =>
            `<a class="botao botao-contorno" href="${escapar(PERFIL.links[chave])}" target="_blank" rel="noopener">${nome}</a>`)
        .join("")
);

mostrarCursos();
