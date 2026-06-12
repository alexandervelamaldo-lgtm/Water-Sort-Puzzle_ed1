/* ==========================================================================
   Water Sort Puzzle - Lógica de la INTERFAZ (VISTA / cliente)
   Se comunica con el back-end (controlador Flask) mediante peticiones fetch
   a las rutas /api/*. Dibuja los tubos, gestiona la selección origen->destino,
   las animaciones, el historial y el mensaje de victoria.
   ========================================================================== */

"use strict";

// --------- Estado del cliente ---------
let estadoActual = null;   // último estado recibido del servidor
let seleccionado = null;   // índice del tubo elegido como ORIGEN (o null)
let bloqueado = false;     // evita acciones mientras hay una petición en curso

// --------- Referencias a elementos del DOM ---------
const tablero    = document.getElementById("tablero");
const contador   = document.getElementById("contador-movimientos");
const selDific   = document.getElementById("dificultad");
const btnDeshacer = document.getElementById("btn-deshacer");

// ======================================================================== //
//  UTILIDADES DE RED
// ======================================================================== //
async function postJSON(url, cuerpo) {
    const respuesta = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(cuerpo || {}),
    });
    return respuesta.json();
}

async function getJSON(url) {
    const respuesta = await fetch(url);
    return respuesta.json();
}

// ======================================================================== //
//  DIBUJAR EL TABLERO
// ======================================================================== //
/**
 * Dibuja todos los tubos a partir del estado.
 * @param {Object} estado  estado público devuelto por el servidor
 * @param {Object|null} animar  {indice, cantidad} -> segmentos a animar (recién vertidos)
 */
function render(estado, animar = null) {
    estadoActual = estado;

    // Datos del marcador
    contador.textContent = estado.movimientos;
    btnDeshacer.disabled = !estado.puede_deshacer;
    // Sincronizar el selector de dificultad con la partida actual
    if (estado.dificultad) selDific.value = estado.dificultad;

    // Limpiar y redibujar
    tablero.innerHTML = "";

    estado.tubos.forEach((segmentos, i) => {
        const tubo = document.createElement("div");
        tubo.className = "tubo";
        tubo.dataset.indice = i;
        // La altura del tubo depende de la capacidad (variable CSS).
        tubo.style.setProperty("--capacidad", estado.capacidad);

        // ¿Tubo resuelto? (lleno y de un solo color)
        const lleno = segmentos.length === estado.capacidad;
        const unSoloColor = new Set(segmentos).size === 1;
        if (lleno && unSoloColor) tubo.classList.add("completo");

        // Dibujar cada porción de líquido (cada elemento de la PILA).
        // Se agregan de la base hacia la cima; el CSS (column-reverse) los apila.
        segmentos.forEach((color, idx) => {
            const seg = document.createElement("div");
            seg.className = "segmento color-" + color;

            // Animar los segmentos recién vertidos (los de más arriba).
            if (animar && animar.indice === i &&
                idx >= segmentos.length - animar.cantidad) {
                seg.classList.add("nuevo");
            }
            tubo.appendChild(seg);
        });

        tubo.addEventListener("click", () => alClicTubo(i));
        tablero.appendChild(tubo);
    });
}

// ======================================================================== //
//  SELECCIÓN Y MOVIMIENTOS
// ======================================================================== //
function alClicTubo(indice) {
    if (bloqueado) return;

    if (seleccionado === null) {
        // Primer clic: elegir ORIGEN (no puede estar vacío).
        if (estadoActual.tubos[indice].length === 0) {
            mostrarToast("Ese tubo está vacío");
            return;
        }
        seleccionar(indice);
    } else if (seleccionado === indice) {
        // Clic en el mismo tubo: cancelar selección.
        deseleccionar();
    } else {
        // Segundo clic: elegir DESTINO e intentar mover.
        const origen = seleccionado;
        const destino = indice;
        deseleccionar();
        mover(origen, destino);
    }
}

function seleccionar(indice) {
    seleccionado = indice;
    const el = tablero.querySelector(`[data-indice="${indice}"]`);
    if (el) el.classList.add("seleccionado");
}

function deseleccionar() {
    if (seleccionado !== null) {
        const el = tablero.querySelector(`[data-indice="${seleccionado}"]`);
        if (el) el.classList.remove("seleccionado");
    }
    seleccionado = null;
}

async function mover(origen, destino) {
    bloqueado = true;

    // Recordamos cuántos segmentos tenía el destino para animar los nuevos.
    const largoPrevioDestino = estadoActual.tubos[destino].length;

    const resp = await postJSON("/api/mover", { origen, destino });

    if (!resp.ok) {
        mostrarToast(resp.error || "Movimiento no válido");
        if (resp.estado) render(resp.estado);
        bloqueado = false;
        return;
    }

    const nuevoEstado = resp.estado;
    const diff = nuevoEstado.tubos[destino].length - largoPrevioDestino;
    const animar = diff > 0 ? { indice: destino, cantidad: diff } : null;

    render(nuevoEstado, animar);

    if (nuevoEstado.ganado) {
        // Pequeña pausa para que se vea la última animación.
        setTimeout(() => mostrarVictoria(nuevoEstado), 350);
    }
    bloqueado = false;
}

// ======================================================================== //
//  ACCIONES DE LOS BOTONES
// ======================================================================== //
async function nuevoJuego() {
    if (bloqueado) return;
    bloqueado = true;
    deseleccionar();
    cerrarModal("modal-victoria");
    const dificultad = selDific.value;
    const estado = await postJSON("/api/nuevo", { dificultad });
    render(estado);
    mostrarToast("¡Nuevo juego (" + dificultad + ")!");
    bloqueado = false;
}

async function reiniciar() {
    if (bloqueado) return;
    bloqueado = true;
    deseleccionar();
    cerrarModal("modal-victoria");
    const resp = await postJSON("/api/reiniciar", {});
    render(resp.estado);
    mostrarToast("Partida reiniciada");
    bloqueado = false;
}

async function deshacer() {
    if (bloqueado) return;
    bloqueado = true;
    deseleccionar();
    const resp = await postJSON("/api/deshacer", {});
    if (!resp.ok) {
        mostrarToast("No hay movimientos para deshacer");
    } else {
        render(resp.estado);
    }
    bloqueado = false;
}

async function pedirSugerencia() {
    if (bloqueado) return;
    bloqueado = true;
    const resp = await postJSON("/api/sugerencia", {});
    bloqueado = false;

    if (!resp.ok) {
        mostrarToast(resp.error || "No se encontró ninguna pista");
        return;
    }
    resaltarSugerencia(resp.sugerencia.origen, resp.sugerencia.destino);
}

function resaltarSugerencia(origen, destino) {
    const eo = tablero.querySelector(`[data-indice="${origen}"]`);
    const ed = tablero.querySelector(`[data-indice="${destino}"]`);
    if (eo) eo.classList.add("sugerido-origen");
    if (ed) ed.classList.add("sugerido-destino");
    setTimeout(() => {
        if (eo) eo.classList.remove("sugerido-origen");
        if (ed) ed.classList.remove("sugerido-destino");
    }, 3000);
    mostrarToast(`Pista: mueve el tubo ${origen + 1} → tubo ${destino + 1}`);
}

async function mostrarHistorial() {
    const data = await getJSON("/api/historial");
    const lista = document.getElementById("lista-historial");
    lista.innerHTML = "";

    if (!data.historial.length) {
        const li = document.createElement("li");
        li.className = "vacio";
        li.textContent = "Aún no se ha realizado ningún movimiento.";
        lista.appendChild(li);
    } else {
        data.historial.forEach((m) => {
            const li = document.createElement("li");
            li.textContent =
                `Tubo ${m.origen + 1} → Tubo ${m.destino + 1} ` +
                `(${m.cantidad} × ${m.color})`;
            lista.appendChild(li);
        });
    }
    abrirModal("modal-historial");
}

// ======================================================================== //
//  MODALES Y TOAST
// ======================================================================== //
function mostrarVictoria(estado) {
    document.getElementById("victoria-movimientos").textContent = estado.movimientos;
    abrirModal("modal-victoria");
}

function abrirModal(id)  { document.getElementById(id).classList.remove("oculto"); }
function cerrarModal(id) { document.getElementById(id).classList.add("oculto"); }

let toastTimer = null;
function mostrarToast(mensaje) {
    const t = document.getElementById("toast");
    t.textContent = mensaje;
    t.classList.add("visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove("visible"), 2200);
}

// ======================================================================== //
//  INICIALIZACIÓN
// ======================================================================== //
function inicializar() {
    // Botones de acción
    document.getElementById("btn-nuevo").addEventListener("click", nuevoJuego);
    document.getElementById("btn-reiniciar").addEventListener("click", reiniciar);
    document.getElementById("btn-deshacer").addEventListener("click", deshacer);
    document.getElementById("btn-sugerencia").addEventListener("click", pedirSugerencia);
    document.getElementById("btn-historial").addEventListener("click", mostrarHistorial);

    // Botones de los modales
    document.getElementById("btn-jugar-otra").addEventListener("click", nuevoJuego);
    document.getElementById("btn-cerrar-historial")
        .addEventListener("click", () => cerrarModal("modal-historial"));

    // Cargar el estado inicial de la partida.
    getJSON("/api/estado").then((estado) => render(estado));
}

document.addEventListener("DOMContentLoaded", inicializar);
