// ==========================================
// Botón de idioma: textos en español e inglés
// ==========================================
// Cada idioma tiene las mismas claves (inicio, deportes, ...).
// En el HTML, cada texto que se traduce tiene data-texto con su clave,
// y cada botón ES / EN tiene data-idioma="es" o data-idioma="en".
// El idioma elegido se guarda en localStorage para que no se pierda.
// Se traducen el menú, el pie de página y la página de Inicio.
// Lo que escribe el coach (títulos de los avisos) y los nombres
// (Ollinkan, Deportivo Tepalcates, deportes) no se traducen.

const textos = {
    // Español (el idioma que ya tiene la página)
    es: {
        // Menú principal (base.html)
        inicio: "Inicio",
        deportes: "Deportes",
        tuDeporte: "Tu deporte",
        avisos: "Avisos",
        inscribete: "Inscríbete",

        // Pie de página (base.html)
        pieLema: "Juntos por una comunidad más fuerte",
        pieHorario: "Abierto de lunes a viernes y sábados",
        pieAdmin: "Acceso administrador",

        // Inicio: portada (index.html)
        tituloMuevete: "Muévete",
        tituloHoy: "Hoy,",
        tituloPorUnMejor: "Por un mejor",
        tituloManana: "Mañana",
        portadaFrase: "El deporte también es una forma de prevenir.",
        portadaEnlace: "Conoce nuestras actividades deportivas →",
        portadaFoto: "Foto: alberca o cancha del Deportivo Tepalcates",
        palabraDisciplina: "Disciplina",
        palabraSalud: "Salud",
        palabraComunidad: "Comunidad",

        // Inicio: las 6 tarjetas de color (la clave de cada una está en app.py)
        saludTitulo: "Mejora tu salud",
        saludFrase: "Tu cuerpo también merece atención.",
        comunidadTitulo: "Conoce la comunidad",
        comunidadFrase: "Comparte, motívate y haz nuevos amigos.",
        prevencionTitulo: "Previene adicciones",
        prevencionFrase: "El deporte te da fuerza, disciplina y nuevas metas.",
        disfrutaTitulo: "Disfruta el deporte",
        disfrutaFrase: "11 disciplinas para elegir en tu deportivo.",
        menteTitulo: "Fortalece tu mente",
        menteFrase: "El deporte también te da equilibrio.",
        tepalcatesTitulo: "Conoce el Tepalcates",
        tepalcatesFrase: "Un espacio para crecer, compartir y lograr más.",

        // Inicio: franja "un solo paso"
        pasoLinea1: "Grandes logros también",
        pasoLinea2: "empiezan con",
        pasoRosa: "un solo paso",
        encuentraDeporte: "Encuentra tu deporte",

        // Inicio: tarjeta de avisos (el título usa la clave "avisos" del menú)
        verTodos: "Ver todos →",
        tipoHorario: "Cambio de horario",
        tipoSuspension: "Suspensión de clases",
        tipoNueva: "Nueva actividad",
        tipoAviso: "Aviso",

        // Inicio: próximos eventos (la clave de cada evento está en app.py)
        eventosTitulo: "Próximos eventos",
        torneoFutbol: "Torneo interno de fútbol",
        exhibicionKarate: "Exhibición de karate",
        carreraFamiliar: "Carrera atlética familiar",

        // Meses cortos de los eventos
        mesEne: "ene", mesFeb: "feb", mesMar: "mar", mesAbr: "abr",
        mesMay: "may", mesJun: "jun", mesJul: "jul", mesAgo: "ago",
        mesSep: "sep", mesOct: "oct", mesNov: "nov", mesDic: "dic"
    },

    // Inglés
    en: {
        // Menú principal
        inicio: "Home",
        deportes: "Sports",
        tuDeporte: "Your sport",
        avisos: "News",
        inscribete: "Sign up",

        // Pie de página
        pieLema: "Together for a stronger community",
        pieHorario: "Open Monday to Friday and Saturdays",
        pieAdmin: "Admin access",

        // Inicio: portada
        tituloMuevete: "Move",
        tituloHoy: "today,",
        tituloPorUnMejor: "for a better",
        tituloManana: "tomorrow",
        portadaFrase: "Sports are also a form of prevention.",
        portadaEnlace: "Discover our sports activities →",
        portadaFoto: "Photo: pool or court at Deportivo Tepalcates",
        palabraDisciplina: "Discipline",
        palabraSalud: "Health",
        palabraComunidad: "Community",

        // Inicio: las 6 tarjetas de color
        saludTitulo: "Improve your health",
        saludFrase: "Your body deserves care too.",
        comunidadTitulo: "Meet the community",
        comunidadFrase: "Share, get motivated and make new friends.",
        prevencionTitulo: "Prevent addictions",
        prevencionFrase: "Sports give you strength, discipline and new goals.",
        disfrutaTitulo: "Enjoy sports",
        disfrutaFrase: "11 disciplines to choose from at your sports center.",
        menteTitulo: "Strengthen your mind",
        menteFrase: "Sports also give you balance.",
        tepalcatesTitulo: "Discover Tepalcates",
        tepalcatesFrase: "A place to grow, share and achieve more.",

        // Inicio: franja "un solo paso"
        pasoLinea1: "Great achievements also",
        pasoLinea2: "start with",
        pasoRosa: "a single step",
        encuentraDeporte: "Find your sport",

        // Inicio: tarjeta de avisos
        verTodos: "See all →",
        tipoHorario: "Schedule change",
        tipoSuspension: "Classes canceled",
        tipoNueva: "New activity",
        tipoAviso: "Notice",

        // Inicio: próximos eventos
        eventosTitulo: "Upcoming events",
        torneoFutbol: "In-house soccer tournament",
        exhibicionKarate: "Karate exhibition",
        carreraFamiliar: "Family fun run",

        // Meses cortos de los eventos
        mesEne: "jan", mesFeb: "feb", mesMar: "mar", mesAbr: "apr",
        mesMay: "may", mesJun: "jun", mesJul: "jul", mesAgo: "aug",
        mesSep: "sep", mesOct: "oct", mesNov: "nov", mesDic: "dec"
    }
};

// Nombres completos de los meses, para las fechas de los avisos
const meses = {
    es: ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    en: ["January", "February", "March", "April", "May", "June", "July",
         "August", "September", "October", "November", "December"]
};

// ==========================================
// Escribir una fecha en el idioma elegido
// ==========================================
// El elemento tiene data-fecha="2026-09-18".
// Español: "18 de septiembre de 2026". Inglés: "September 18, 2026".
function escribirFecha(elemento, idioma) {
    const partes = elemento.dataset.fecha.split("-");   // ["2026", "09", "18"]
    const anio = partes[0];
    const mes = Number(partes[1]);    // "09" -> 9
    const dia = Number(partes[2]);    // "18" -> 18
    const nombreMes = meses[idioma][mes - 1];   // la lista empieza en 0

    // Si la fecha no es válida, dejamos el texto como estaba
    if (!nombreMes || !dia || !anio) {
        return;
    }

    if (idioma === "en") {
        elemento.textContent = nombreMes + " " + dia + ", " + anio;
    } else {
        elemento.textContent = dia + " de " + nombreMes + " de " + anio;
    }
}

// ==========================================
// Cambiar el idioma de la página
// ==========================================
// idioma es "es" o "en".
function cambiarIdioma(idioma) {
    // Los textos del idioma elegido
    const textosDelIdioma = textos[idioma];

    // Si llega un idioma que no existe, no hacemos nada
    if (!textosDelIdioma) {
        return;
    }

    // 1. Cambiar cada texto de la página que tenga data-texto
    const elementos = document.querySelectorAll("[data-texto]");
    elementos.forEach(function (elemento) {
        const clave = elemento.dataset.texto;   // por ejemplo "inicio"
        // Si falta la clave, dejamos el texto como está (así nunca sale "undefined")
        if (textosDelIdioma[clave] !== undefined) {
            elemento.textContent = textosDelIdioma[clave];
            // 3. Marcamos el idioma SOLO en este texto (ver la nota de abajo)
            elemento.lang = idioma;
        }
    });

    // 2. Cambiar las fechas que tengan data-fecha
    const fechas = document.querySelectorAll("[data-fecha]");
    fechas.forEach(function (elemento) {
        escribirFecha(elemento, idioma);
        elemento.lang = idioma;
    });

    // Nota sobre "lang" (ayuda a los lectores de pantalla a escoger la voz):
    // NO lo cambiamos en toda la página (<html lang>), porque casi todas las
    // páginas siguen en español: solo se traducen el menú, el pie y el Inicio.
    // Si pusiéramos <html lang="en">, el lector leería el español con voz en inglés.
    // Por eso cada texto traducido lleva su propio lang (paso 3, arriba).

    // 4. Marcar el botón ES o EN que se eligió
    const botones = document.querySelectorAll(".idioma-opcion");
    botones.forEach(function (boton) {
        if (boton.dataset.idioma === idioma) {
            boton.classList.add("actual");
            boton.setAttribute("aria-pressed", "true");
        } else {
            boton.classList.remove("actual");
            boton.setAttribute("aria-pressed", "false");
        }
    });
}

// ==========================================
// Guardar y leer el idioma en localStorage
// ==========================================
// localStorage guarda datos en el navegador aunque se cambie de página o se recargue.
// Usamos try/catch porque algunos navegadores lo bloquean (por ejemplo, en modo privado).

function guardarIdioma(idioma) {
    try {
        localStorage.setItem("idioma", idioma);
    } catch (error) {
        // No se pudo guardar: la página cambia igual, solo que no se recordará
    }
}

function leerIdioma() {
    let guardado = null;
    try {
        guardado = localStorage.getItem("idioma");
    } catch (error) {
        // No se pudo leer: usamos español
    }

    // Solo aceptamos "es" o "en"; cualquier otra cosa (o nada) es español
    if (guardado === "es" || guardado === "en") {
        return guardado;
    }
    return "es";
}

// ==========================================
// Clic en ES o EN
// ==========================================
// Algunas páginas no tienen menú (login, panel, bienvenida);
// ahí no hay botones y este código no hace nada.
const botonesIdioma = document.querySelectorAll(".idioma-opcion");
botonesIdioma.forEach(function (boton) {
    boton.addEventListener("click", function () {
        const idioma = boton.dataset.idioma;   // "es" o "en"
        cambiarIdioma(idioma);
        guardarIdioma(idioma);
    });
});

// ==========================================
// Al cargar la página: aplicar el idioma guardado
// ==========================================
cambiarIdioma(leerIdioma());
