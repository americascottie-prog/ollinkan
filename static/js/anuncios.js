// anuncios.js: ayudas para los avisos (anuncios).
//
// Se usa en dos páginas:
//   - el panel del administrador: contador de letras, vista previa,
//     revisión de cada campo y ventana para confirmar al eliminar.
//   - la página pública de Avisos: filtro por tipo sin recargar.
//
// Todo esto solo AYUDA: la página funciona igual sin JavaScript,
// y la revisión que cuenta es la de Flask (validar_anuncio en app.py).
//
// Importante: el texto que escribe la persona se pone con textContent,
// NUNCA con innerHTML. textContent lo muestra como texto, así que si alguien
// escribe <script>, se ve tal cual y no se ejecuta.

// ¿La persona pidió menos movimiento en su sistema? (true o false)
var menosMovimiento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Nombres de los meses para la vista previa (igual que en app.py)
var MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
             "agosto", "septiembre", "octubre", "noviembre", "diciembre"];


// ==========================================
// 1. Formulario "Crear anuncio" (panel)
// ==========================================

var formulario = document.getElementById("form-anuncio");

if (formulario) {
    var campoTitulo = document.getElementById("titulo");
    var campoMensaje = document.getElementById("mensaje");
    var campoTipo = document.getElementById("tipo");
    var campoFecha = document.getElementById("fecha");

    // Partes de la vista previa (la tarjeta dentro de .vista-previa)
    var previa = formulario.querySelector(".vista-previa .aviso");
    var previaTitulo = previa.querySelector(".aviso-titulo");
    var previaMensaje = previa.querySelector(".aviso-mensaje");
    var previaEtiqueta = previa.querySelector(".etiqueta");
    var previaIcono = previa.querySelector(".aviso-icono");
    var previaImagen = previa.querySelector(".aviso-icono img");
    var previaFecha = previa.querySelector(".aviso-fecha time");

    // Las clases de color que puede tener la etiqueta y el icono
    var CLASES_TIPO = ["horario", "suspension", "nueva", "aviso"];

    // Desde aquí JavaScript muestra los mensajes de error en español,
    // así que apagamos los globitos automáticos del navegador.
    formulario.noValidate = true;

    // ----- Contador de letras -----
    function actualizarContador(campo, idContador) {
        var contador = document.getElementById(idContador);
        var maximo = campo.maxLength;               // sale del atributo maxlength
        var usadas = campo.value.length;
        contador.textContent = usadas + "/" + maximo;
        // Si ya va en más del 90 %, el contador se pone rosa
        if (usadas > maximo * 0.9) {
            contador.classList.add("casi-lleno");
        } else {
            contador.classList.remove("casi-lleno");
        }
    }

    // ----- Fecha en español: "2026-09-18" -> "18 de septiembre de 2026" -----
    function fechaEnEspanol(texto) {
        var partes = texto.split("-");               // ["2026", "09", "18"]
        if (partes.length !== 3) {
            return texto;
        }
        var mes = parseInt(partes[1], 10);           // "09" -> 9
        var dia = parseInt(partes[2], 10);
        if (isNaN(mes) || isNaN(dia) || mes < 1 || mes > 12) {
            return texto;
        }
        return dia + " de " + MESES[mes - 1] + " de " + partes[0];
    }

    // ----- Vista previa -----
    function actualizarVistaPrevia() {
        // Si un campo está vacío, mostramos un texto de ejemplo
        previaTitulo.textContent = campoTitulo.value.trim() || "Título del anuncio";
        previaMensaje.textContent = campoMensaje.value.trim() || "El mensaje aparecerá aquí.";
        previaFecha.textContent = campoFecha.value ? fechaEnEspanol(campoFecha.value) : "(sin fecha)";

        // Tipo: cambia el texto de la etiqueta, su color y el icono
        var opcion = campoTipo.options[campoTipo.selectedIndex];
        previaEtiqueta.textContent = opcion.value;
        for (var i = 0; i < CLASES_TIPO.length; i++) {
            previaEtiqueta.classList.remove(CLASES_TIPO[i]);
            previaIcono.classList.remove(CLASES_TIPO[i]);
        }
        previaEtiqueta.classList.add(opcion.dataset.clase);
        previaIcono.classList.add(opcion.dataset.clase);
        previaImagen.src = opcion.dataset.icono;
    }

    // ----- Revisión de cada campo -----
    // Regresa el mensaje de error, o "" si el campo está bien
    function revisar(campo) {
        var valor = campo.value.trim();
        if (campo === campoTitulo && (valor.length < 3 || valor.length > 80)) {
            return "El título debe tener entre 3 y 80 caracteres.";
        }
        if (campo === campoMensaje && (valor.length < 10 || valor.length > 400)) {
            return "El mensaje debe tener entre 10 y 400 caracteres.";
        }
        if (campo === campoTipo && valor === "") {
            return "Elige uno de los tipos de la lista.";
        }
        if (campo === campoFecha && !/^\d{4}-\d{2}-\d{2}$/.test(valor)) {
            return "Escribe una fecha válida.";
        }
        return "";
    }

    // Muestra (o quita) el error debajo del campo.
    // aria-invalid le dice al lector de pantalla que el campo está mal;
    // el texto del error ya está conectado al campo con aria-describedby.
    function mostrarError(campo) {
        var mensaje = revisar(campo);
        var error = document.getElementById("error-" + campo.id);
        error.textContent = mensaje;
        if (mensaje === "") {
            campo.removeAttribute("aria-invalid");
            return true;
        }
        campo.setAttribute("aria-invalid", "true");
        return false;
    }

    // Mientras escribe: contador y vista previa
    campoTitulo.addEventListener("input", function () {
        actualizarContador(campoTitulo, "contador-titulo");
        actualizarVistaPrevia();
    });
    campoMensaje.addEventListener("input", function () {
        actualizarContador(campoMensaje, "contador-mensaje");
        actualizarVistaPrevia();
    });
    campoTipo.addEventListener("change", actualizarVistaPrevia);
    campoFecha.addEventListener("input", actualizarVistaPrevia);

    // Al salir de cada campo ("blur"), lo revisamos
    var campos = [campoTitulo, campoMensaje, campoTipo, campoFecha];
    for (var i = 0; i < campos.length; i++) {
        campos[i].addEventListener("blur", function (evento) {
            mostrarError(evento.target);
        });
    }

    // Al enviar: revisamos todo. Si algo está mal, no se envía
    // y el cursor se va al primer campo con error.
    formulario.addEventListener("submit", function (evento) {
        var primeroConError = null;
        for (var i = 0; i < campos.length; i++) {
            var bien = mostrarError(campos[i]);
            if (!bien && primeroConError === null) {
                primeroConError = campos[i];
            }
        }
        if (primeroConError !== null) {
            evento.preventDefault();
            primeroConError.focus();
        }
    });

    // Al cargar la página, dejamos todo al día
    actualizarContador(campoTitulo, "contador-titulo");
    actualizarContador(campoMensaje, "contador-mensaje");
    actualizarVistaPrevia();
}


// ==========================================
// 2. Ventana para confirmar al eliminar (panel)
// ==========================================

var ventana = document.getElementById("modal-eliminar");

// showModal() es lo que abre un <dialog>. Si el navegador es muy viejo
// y no lo tiene, no hacemos nada: el botón Eliminar funciona normal.
if (ventana && typeof ventana.showModal === "function") {
    var botonCancelar = document.getElementById("modal-cancelar");
    var botonConfirmar = document.getElementById("modal-confirmar");
    var textoAnuncio = document.getElementById("modal-eliminar-anuncio");

    var formularioPendiente = null;   // el formulario que se va a enviar si confirma
    var botonQueAbrio = null;         // para regresarle el foco al cerrar

    var formulariosEliminar = document.querySelectorAll(".form-eliminar");
    for (var i = 0; i < formulariosEliminar.length; i++) {
        formulariosEliminar[i].addEventListener("submit", function (evento) {
            // Detenemos el envío y primero preguntamos
            evento.preventDefault();
            formularioPendiente = evento.target;
            botonQueAbrio = formularioPendiente.querySelector("button");
            // El título del anuncio, como texto (textContent)
            textoAnuncio.textContent = "«" + formularioPendiente.dataset.titulo + "»";
            ventana.showModal();
            botonCancelar.focus();   // el foco empieza en "Cancelar" (la opción segura)
        });
    }

    botonCancelar.addEventListener("click", function () {
        ventana.close();
    });

    botonConfirmar.addEventListener("click", function () {
        // .submit() envía el formulario POST sin volver a pasar por la pregunta
        formularioPendiente.submit();
    });

    // Escape cierra el <dialog> solo. Al cerrarse (por lo que sea),
    // regresamos el foco al botón Eliminar que lo abrió.
    ventana.addEventListener("close", function () {
        if (botonQueAbrio) {
            botonQueAbrio.focus();
        }
    });

    // Foco atrapado: con Tab el foco da vueltas entre los dos botones
    // y no se escapa a la página de atrás.
    ventana.addEventListener("keydown", function (evento) {
        if (evento.key !== "Tab") {
            return;
        }
        if (evento.shiftKey && document.activeElement === botonCancelar) {
            evento.preventDefault();
            botonConfirmar.focus();
        } else if (!evento.shiftKey && document.activeElement === botonConfirmar) {
            evento.preventDefault();
            botonCancelar.focus();
        }
    });
}


// ==========================================
// 3. Filtro por tipo sin recargar (página de Avisos)
// ==========================================

// Solo filtramos aquí mismo si la página tiene TODOS los avisos
// (data-todos="si": sin filtro y en una sola página). Si no, los
// enlaces de los filtros recargan la página normal, con Flask.
var lista = document.querySelector('.lista-avisos[data-todos="si"]');

if (lista) {
    var chips = document.querySelectorAll(".chips .chip");
    var tarjetas = lista.querySelectorAll(".aviso");
    var sinResultados = document.getElementById("avisos-sin-resultados");
    var DURACION = 250;   // milisegundos, igual que la transición del CSS

    function esconder(tarjeta) {
        if (tarjeta.hidden) {
            return;
        }
        tarjeta.classList.add("saliendo");   // se desvanece (opacity) y se encoge (transform)
        if (menosMovimiento) {
            tarjeta.hidden = true;
        } else {
            setTimeout(function () {
                // Solo la escondemos si sigue "saliendo" (por si cambiaron de filtro rápido)
                if (tarjeta.classList.contains("saliendo")) {
                    tarjeta.hidden = true;
                }
            }, DURACION);
        }
    }

    function mostrar(tarjeta) {
        if (!tarjeta.hidden && !tarjeta.classList.contains("saliendo")) {
            return;
        }
        tarjeta.hidden = false;
        // Leer offsetWidth obliga al navegador a acomodar la tarjeta (todavía
        // transparente) antes de seguir; así, al quitar "saliendo", se nota
        // la transición al aparecer.
        void tarjeta.offsetWidth;
        tarjeta.classList.remove("saliendo");
    }

    for (var i = 0; i < chips.length; i++) {
        chips[i].addEventListener("click", function (evento) {
            evento.preventDefault();
            var chip = evento.currentTarget;
            var tipo = chip.dataset.tipo;   // "" quiere decir "Todos"

            // Marcamos el filtro elegido
            for (var j = 0; j < chips.length; j++) {
                chips[j].classList.remove("activo");
                chips[j].removeAttribute("aria-current");
            }
            chip.classList.add("activo");
            chip.setAttribute("aria-current", "true");

            // Mostramos u ocultamos cada aviso
            var visibles = 0;
            for (var k = 0; k < tarjetas.length; k++) {
                if (tipo === "" || tarjetas[k].dataset.tipo === tipo) {
                    mostrar(tarjetas[k]);
                    visibles = visibles + 1;
                } else {
                    esconder(tarjetas[k]);
                }
            }
            sinResultados.hidden = visibles > 0;

            // Cambiamos la dirección (sin recargar), así si recargan
            // o comparten el enlace, se queda el mismo filtro
            history.replaceState(null, "", chip.href);
        });
    }
}
