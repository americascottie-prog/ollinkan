# Ollinkan: página web del Deportivo Tepalcates
# Promueve las actividades deportivas como prevención de adicciones.

# os sirve para revisar si un archivo existe (viene incluido con Python)
import os

# Flask: plantillas, datos de la dirección, errores, mensajes, redirecciones y sesión
from flask import Flask, render_template, request, abort, flash, redirect, url_for, session

# wraps sirve para crear el decorador login_requerido (viene con Python)
from functools import wraps

# check_password_hash compara una contraseña con su hash (viene con Flask)
from werkzeug.security import check_password_hash

# datetime sirve para revisar que una fecha exista (viene con Python)
from datetime import datetime

# Flask-WTF: protección CSRF (ver más abajo). Es la única librería aparte de Flask.
from flask_wtf.csrf import CSRFProtect, CSRFError

# Los datos de los deportes están en datos.py
from datos import DEPORTES, FILTROS, PREGUNTAS, buscar_deporte

# El contenido de las páginas de las tarjetas del Inicio está en contenido.py
from contenido import (PAGINA_SALUD, PAGINA_MENTE, PAGINA_PREVENCION,
                       PAGINA_COMUNIDAD, PAGINA_TEPALCATES)

# Las funciones de la base de datos están en database.py
from database import (crear_tablas, guardar_inscripcion, crear_administrador_inicial,
                      buscar_administrador, obtener_inscripciones,
                      crear_usuario, buscar_usuario, inscripciones_de_usuario,
                      guardar_anuncio, obtener_anuncios, contar_anuncios,
                      buscar_anuncio, actualizar_anuncio, eliminar_anuncio)

# Creamos la aplicación
app = Flask(__name__)

# Clave que firma la sesión; en internet se debe poner la variable de entorno SECRET_KEY
app.secret_key = os.environ.get("SECRET_KEY", "solo-para-desarrollo-ollinkan")

# CSRF: cada formulario POST lleva un código secreto; sin él, Flask-WTF lo rechaza.
# TIME_LIMIT None: el código dura toda la sesión.
app.config["WTF_CSRF_TIME_LIMIT"] = None
csrf = CSRFProtect(app)

def preparar_base_de_datos():
    """Crea las tablas y el primer administrador si faltan (si ya existen, no cambia nada)."""
    crear_tablas()
    # Usuario y contraseña se pueden cambiar con variables de entorno
    crear_administrador_inicial(
        os.environ.get("ADMIN_USUARIO", "coach"),
        os.environ.get("ADMIN_PASSWORD", "tepalcates2026"),
    )


# La preparamos al iniciar la app
preparar_base_de_datos()


def existe_imagen(archivo):
    """Dice si existe una imagen dentro de static/img (True o False)."""
    ruta = os.path.join(app.static_folder, "img", archivo)
    return os.path.exists(ruta)


# Así las plantillas también pueden usar existe_imagen(...)
app.jinja_env.globals["existe_imagen"] = existe_imagen


# Nombres de los meses en español. Los escribimos nosotros para no depender
# del idioma de la computadora donde corre la página.
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


@app.template_filter("fecha_es")
def fecha_es(texto):
    """Filtro de Jinja: convierte "2026-09-18" en "18 de septiembre de 2026".
    En la plantilla se usa así: {{ anuncio.fecha|fecha_es }}"""
    try:
        fecha = datetime.strptime(texto, "%Y-%m-%d")
    except (ValueError, TypeError):
        return texto   # si no es una fecha válida, la dejamos como venía
    # fecha.month va de 1 a 12; la lista empieza en 0, por eso le restamos 1
    return "{} de {} de {}".format(fecha.day, MESES[fecha.month - 1], fecha.year)


# ===== Datos de ejemplo (más adelante vendrán de la base de datos) =====

# Las 6 tarjetas del Inicio. "enlace" es la ruta; "clave" + "Titulo"/"Frase" son sus textos en idiomas.js
TARJETAS_INICIO = [
    {"titulo": "Mejora tu salud", "frase": "Tu cuerpo también merece atención.",
     "color": "#B5176E", "icono": "salud.svg", "enlace": "salud", "clave": "salud"},
    {"titulo": "Conoce la comunidad", "frase": "Comparte, motívate y haz nuevos amigos.",
     "color": "#1D5FD6", "icono": "comunidad.svg", "enlace": "comunidad", "clave": "comunidad"},
    {"titulo": "Previene adicciones", "frase": "El deporte te da fuerza, disciplina y nuevas metas.",
     "color": "#6D28D9", "icono": "escudo.svg", "enlace": "prevencion", "clave": "prevencion"},
    {"titulo": "Disfruta el deporte", "frase": "11 disciplinas para elegir en tu deportivo.",
     "color": "#0E7490", "icono": "ondas.svg", "enlace": "deportes", "clave": "disfruta"},
    {"titulo": "Fortalece tu mente", "frase": "El deporte también te da equilibrio.",
     "color": "#B45309", "icono": "estrella.svg", "enlace": "salud_mental", "clave": "mente"},
    {"titulo": "Conoce el Tepalcates", "frase": "Un espacio para crecer, compartir y lograr más.",
     "color": "#A21CAF", "icono": "ubicacion.svg", "enlace": "tepalcates", "clave": "tepalcates"},
]

# Próximos eventos de ejemplo.
# "clave" es el nombre del evento en static/js/idiomas.js (botón de idioma).
EVENTOS = [
    {"dia": "08", "mes": "nov", "nombre": "Torneo interno de fútbol",
     "hora": "10:00 h", "color": "#6D28D9", "clave": "torneoFutbol"},
    {"dia": "15", "mes": "nov", "nombre": "Exhibición de karate",
     "hora": "12:00 h", "color": "#B5176E", "clave": "exhibicionKarate"},
    {"dia": "22", "mes": "nov", "nombre": "Carrera atlética familiar",
     "hora": "08:00 h", "color": "#1D5FD6", "clave": "carreraFamiliar"},
]


# ===== Páginas de las tarjetas de color del Inicio =====
# Su contenido está en contenido.py; usan info.html (3) y galeria.html (2)

@app.route("/salud")
def salud():
    return render_template("info.html", pagina=PAGINA_SALUD)


@app.route("/salud-mental")
def salud_mental():
    return render_template("info.html", pagina=PAGINA_MENTE)


@app.route("/prevencion")
def prevencion():
    return render_template("info.html", pagina=PAGINA_PREVENCION)


@app.route("/comunidad")
def comunidad():
    return render_template("galeria.html", pagina=PAGINA_COMUNIDAD)


@app.route("/tepalcates")
def tepalcates():
    return render_template("galeria.html", pagina=PAGINA_TEPALCATES)


# Ruta de la página de inicio
@app.route("/")
def inicio():
    # Mandamos los datos a templates/index.html
    return render_template(
        "index.html",
        tarjetas=TARJETAS_INICIO,
        # Los 3 anuncios más recientes (si no hay, la tarjeta "Avisos" no se muestra)
        avisos=obtener_anuncios(limite=3),
        eventos=EVENTOS,
    )


# Lista de deportes, con filtro opcional: /deportes?tipo=combate
@app.route("/deportes")
def deportes():
    # Leemos el filtro de la dirección; si no viene, queda vacío ("Todos")
    tipo = request.args.get("tipo", "")

    if tipo in FILTROS:
        # Guardamos solo los deportes de esa categoría
        categoria = FILTROS[tipo]
        lista = []
        for deporte in DEPORTES:
            if deporte["categoria"] == categoria:
                lista.append(deporte)
    else:
        # Sin filtro (o con uno que no existe) mostramos los 11
        tipo = ""
        lista = DEPORTES

    return render_template("deportes.html", deportes=lista, tipo_actual=tipo)


# Detalle de un deporte: /deportes/natacion
# Una sola plantilla sirve para los 11 deportes.
@app.route("/deportes/<slug>")
def detalle_deporte(slug):
    deporte = buscar_deporte(slug)
    if deporte is None:
        abort(404)
    return render_template("detalle_deporte.html", deporte=deporte)


# Requisitos de un deporte: /deportes/natacion/requisitos
@app.route("/deportes/<slug>/requisitos")
def requisitos_deporte(slug):
    deporte = buscar_deporte(slug)
    if deporte is None:
        abort(404)
    return render_template("requisitos.html", deporte=deporte)


# ===== Test "Encuentra tu deporte" =====

# Cuántas tarjetas se muestran como máximo en el resultado.
# Si se cambia este número, la página se ajusta sola.
MAX_RESULTADOS = 4


def buscar_opcion(pregunta, valor):
    """Regresa la opción de la pregunta que tiene ese valor, o None si no existe."""
    for opcion in pregunta["opciones"]:
        if opcion["valor"] == valor:
            return opcion
    return None


def recomendar_deportes(respuestas):
    """Regresa una lista con los deportes que más puntos sacaron
    (máximo MAX_RESULTADOS).

    respuestas es un diccionario {clave de la pregunta: valor elegido},
    por ejemplo {"equipo": "solo", "agua": "si", ...}.

    Idea: cada deporte empieza con 0 puntos. Por cada respuesta, sumamos
    los puntos que esa opción le da a cada deporte (están en datos.py).
    """
    # 1. Todos los deportes empiezan con 0 puntos
    puntos = {}
    for deporte in DEPORTES:
        puntos[deporte["slug"]] = 0

    # 2. Sumamos los puntos de cada respuesta
    for pregunta in PREGUNTAS:
        opcion = buscar_opcion(pregunta, respuestas[pregunta["clave"]])
        for slug in opcion["puntos"]:
            puntos[slug] = puntos[slug] + opcion["puntos"][slug]

    # 3. Ordenamos los deportes de más a menos puntos.
    #    Esta función le dice a sorted() con qué número comparar cada deporte.
    def puntos_del_deporte(deporte):
        return puntos[deporte["slug"]]

    # De mayor a menor; en un empate se respeta el orden de DEPORTES
    ordenados = sorted(DEPORTES, key=puntos_del_deporte, reverse=True)

    # 4. Nos quedamos con los primeros, sin pasar de MAX_RESULTADOS
    #    y sin incluir deportes que sacaron 0 puntos.
    resultados = []
    for deporte in ordenados:
        if len(resultados) < MAX_RESULTADOS and puntos[deporte["slug"]] > 0:
            resultados.append(deporte)

    return resultados


@app.route("/tu-deporte", methods=["GET", "POST"])
def tu_deporte():
    # Al entrar por primera vez (GET) no hay respuestas ni resultados.
    # Preparamos una respuesta vacía por cada pregunta.
    respuestas = {}
    for pregunta in PREGUNTAS:
        respuestas[pregunta["clave"]] = ""
    resultados = []
    error = ""

    # Cuando se envía el formulario (POST) leemos las respuestas.
    # No las guardamos en ningún lado: solo sirven para esta página.
    if request.method == "POST":
        todas_validas = True
        for pregunta in PREGUNTAS:
            valor = request.form.get(pregunta["clave"], "")
            respuestas[pregunta["clave"]] = valor
            # Revisamos que la respuesta sea una de las opciones de la pregunta
            if buscar_opcion(pregunta, valor) is None:
                todas_validas = False

        if todas_validas:
            resultados = recomendar_deportes(respuestas)
        else:
            error = "Responde las " + str(len(PREGUNTAS)) + " preguntas para ver tu deporte."

    return render_template(
        "tu_deporte.html",
        preguntas=PREGUNTAS,
        respuestas=respuestas,
        resultados=resultados,
        error=error,
    )


# ===== Avisos (anuncios que publica el coach) =====

# Los 4 tipos permitidos: clase (color en el CSS) e icono (en static/img/iconos)
TIPOS_ANUNCIO = {
    "Cambio de horario":    {"clase": "horario",    "icono": "calendario.svg"},
    "Suspensión de clases": {"clase": "suspension", "icono": "prohibido.svg"},
    "Nueva actividad":      {"clase": "nueva",      "icono": "mas.svg"},
    "Aviso":                {"clase": "aviso",      "icono": "megafono.svg"},
}

# Así las plantillas pueden buscar el color y el icono de cada tipo
app.jinja_env.globals["TIPOS_ANUNCIO"] = TIPOS_ANUNCIO

# Cuántos avisos se ven por página en /avisos
AVISOS_POR_PAGINA = 10


@app.route("/avisos")
def avisos():
    # Filtro por tipo: viene en la dirección como ?tipo=Aviso
    tipo = request.args.get("tipo", "")
    if tipo not in TIPOS_ANUNCIO:
        tipo = ""   # sin filtro (o con uno que no existe) mostramos todos

    # Página actual: ?pagina=2. Si no viene o no es un número, es la 1.
    pagina = request.args.get("pagina", "1")
    if pagina.isdigit() and int(pagina) > 0:
        pagina = int(pagina)
    else:
        pagina = 1

    total = contar_anuncios(tipo)
    # Total de páginas: dividimos y redondeamos hacia arriba (mínimo 1).
    # Ejemplo: 23 avisos / 10 por página = 3 páginas.
    total_paginas = max(1, (total + AVISOS_POR_PAGINA - 1) // AVISOS_POR_PAGINA)
    if pagina > total_paginas:
        pagina = total_paginas

    lista = obtener_anuncios(
        tipo,
        limite=AVISOS_POR_PAGINA,
        saltar=(pagina - 1) * AVISOS_POR_PAGINA,
    )

    return render_template(
        "avisos.html",
        avisos=lista,
        tipo_actual=tipo,
        pagina=pagina,
        total_paginas=total_paginas,
        total=total,
    )


@app.route("/avisos/<int:id_anuncio>")
def aviso_detalle(id_anuncio):
    """Un solo aviso. Aquí llega el coach después de publicar uno nuevo."""
    anuncio = buscar_anuncio(id_anuncio)
    if anuncio is None:
        abort(404)

    # Si este aviso se acaba de publicar, mostramos la animación de éxito.
    # session.pop lee el dato Y lo borra: si recargan la página, ya no se repite.
    recien_publicado = session.pop("recien_publicado", None) == id_anuncio

    return render_template("aviso_detalle.html", anuncio=anuncio, recien_publicado=recien_publicado)


# ===== Cuentas: registro, inicio y cierre de sesión =====
# Hay dos tipos de cuenta y las dos entran por /login:
#   - la gente que se inscribe (tabla usuarios): entra con su correo -> session["usuario_id"]
#   - el administrador (tabla administradores): entra con su usuario -> session["admin"]

def login_requerido(funcion):
    """Decorador @login_requerido: solo deja pasar al administrador."""
    @wraps(funcion)   # conserva el nombre de la ruta original (lo necesita url_for)
    def envoltura(*args, **kwargs):
        if "admin" not in session:
            return redirect(url_for("login"))
        return funcion(*args, **kwargs)
    return envoltura


def cuenta_requerida(funcion):
    """Decorador @cuenta_requerida: solo deja pasar a quien tiene cuenta e inició sesión.
    Si no, lo manda a /login y le dice a qué página regresar después."""
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Inicia sesión o regístrate para continuar.", "error")
            return redirect(url_for("login", siguiente=request.endpoint,
                                    deporte=request.args.get("deporte")))
        return funcion(*args, **kwargs)
    return envoltura


# Páginas a las que se puede regresar después de entrar (solo estas, por seguridad)
PAGINAS_DESPUES_DE_ENTRAR = ["inscripcion", "mis_inscripciones"]


def entrar_como_usuario(usuario):
    """Guarda en la sesión quién entró (después de registrarse o de iniciar sesión)."""
    session.clear()
    session["usuario_id"] = usuario["id"]
    session["usuario_nombre"] = usuario["nombre"]
    session["usuario_correo"] = usuario["correo"]


def ir_despues_de_entrar():
    """Regresa a la página que pidió la cuenta (ej. la inscripción) o al Inicio."""
    siguiente = request.args.get("siguiente", "")
    if siguiente in PAGINAS_DESPUES_DE_ENTRAR:
        return redirect(url_for(siguiente, deporte=request.args.get("deporte")))
    return redirect(url_for("inicio"))


def validar_registro(datos):
    """Revisa el formulario de registro y regresa una lista de errores (vacía = todo bien)."""
    errores = []
    if len(datos["nombre"]) < 3 or len(datos["nombre"]) > 100:
        errores.append("Escribe tu nombre completo (de 3 a 100 letras).")
    if "@" not in datos["correo"] or len(datos["correo"]) > 100:
        errores.append("Revisa tu correo electrónico.")
    elif buscar_usuario(datos["correo"]) is not None:
        errores.append("Ya hay una cuenta con ese correo. Inicia sesión.")
    if len(datos["password"]) < 8:
        errores.append("La contraseña debe tener al menos 8 caracteres.")
    if datos["password"] != datos["confirmar"]:
        errores.append("Las dos contraseñas no son iguales.")
    return errores


@app.route("/registro", methods=["GET", "POST"])
def registro():
    datos = {"nombre": "", "correo": "", "password": "", "confirmar": ""}

    if request.method == "POST":
        datos["nombre"] = request.form.get("nombre", "").strip()
        # El correo se guarda en minúsculas: "Ana@Correo.com" y "ana@correo.com" son el mismo
        datos["correo"] = request.form.get("correo", "").strip().lower()
        datos["password"] = request.form.get("password", "")
        datos["confirmar"] = request.form.get("confirmar", "")

        errores = validar_registro(datos)
        if len(errores) > 0:
            for error in errores:
                flash(error, "error")
        else:
            crear_usuario(datos["nombre"], datos["correo"], datos["password"])
            # Recién registrado: ya entra con su cuenta
            entrar_como_usuario(buscar_usuario(datos["correo"]))
            return ir_despues_de_entrar()

    # La contraseña nunca se vuelve a mandar a la página
    return render_template("registro.html", nombre=datos["nombre"], correo=datos["correo"])


@app.route("/login", methods=["GET", "POST"])
def login():
    # Si ya inició sesión, no tiene caso volver a entrar
    if "admin" in session:
        return redirect(url_for("admin_panel"))
    if "usuario_id" in session:
        return redirect(url_for("inicio"))

    error = ""
    correo = ""

    if request.method == "POST":
        # .lower(): "Coach" y "coach" son el mismo. La contraseña NO se cambia.
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        # 1. ¿Es el administrador? (entra con su usuario, ej. "coach")
        admin = buscar_administrador(correo)
        # check_password_hash cifra la contraseña escrita y la compara con el hash guardado
        if admin is not None and check_password_hash(admin["password_hash"], password):
            session.clear()
            session["admin"] = admin["usuario"]
            return redirect(url_for("admin_panel"))

        # 2. ¿Es alguien con cuenta? (entra con su correo)
        usuario = buscar_usuario(correo)
        if usuario is not None and check_password_hash(usuario["password_hash"], password):
            entrar_como_usuario(usuario)
            return ir_despues_de_entrar()

        # Mismo mensaje si falla el correo o la contraseña:
        # así no le decimos a un intruso cuál de los dos existe
        error = "Correo o contraseña incorrectos."

    return render_template("login.html", error=error, correo=correo)


@app.route("/logout")
def logout():
    session.clear()   # borra todo lo guardado en la sesión
    return redirect(url_for("inicio"))


@app.route("/mis-inscripciones")
@cuenta_requerida
def mis_inscripciones():
    filas = inscripciones_de_usuario(session["usuario_id"])
    return render_template("mis_inscripciones.html", inscripciones=filas)


# ===== Inscripción =====

HORARIOS = ["Lunes a viernes", "Sábados"]


def validar_inscripcion(datos):
    """Revisa los datos del formulario y regresa una lista de errores.
    Si la lista está vacía, todo está bien."""
    errores = []

    # Campos obligatorios
    if datos["nombre"] == "":
        errores.append("Escribe tu nombre completo.")
    if datos["edad"] == "":
        errores.append("Escribe tu edad.")
    if datos["telefono"] == "":
        errores.append("Escribe tu teléfono.")
    if buscar_deporte(datos["disciplina"]) is None:
        errores.append("Elige una disciplina.")

    # Edad: debe ser un número entre 4 y 99
    edad = None
    if datos["edad"] != "":
        if datos["edad"].isdigit():
            edad = int(datos["edad"])
            if edad < 4 or edad > 99:
                errores.append("La edad debe estar entre 4 y 99 años.")
        else:
            errores.append("La edad debe ser un número.")

    # Teléfono: exactamente 10 dígitos
    if datos["telefono"] != "":
        if not (datos["telefono"].isdigit() and len(datos["telefono"]) == 10):
            errores.append("El teléfono debe tener 10 dígitos, sin espacios.")

    # Correo: es opcional, pero si lo escriben debe tener @
    if datos["correo"] != "" and "@" not in datos["correo"]:
        errores.append("Revisa tu correo electrónico.")

    # Horario: solo las dos opciones de la lista
    if datos["horario"] not in HORARIOS:
        errores.append("Elige un horario.")

    # Menores de 18: el nombre del tutor es obligatorio
    if edad is not None and edad < 18 and datos["tutor"] == "":
        errores.append("Como eres menor de 18 años, escribe el nombre de tu padre, madre o tutor.")

    return errores


@app.route("/inscripcion", methods=["GET", "POST"])
@cuenta_requerida
def inscripcion():
    # Valores iniciales del formulario: nombre y correo salen de su cuenta.
    # Si viene ?deporte=natacion en la dirección, esa disciplina queda elegida.
    datos = {
        "nombre": session["usuario_nombre"],
        "edad": "",
        "telefono": "",
        "correo": session["usuario_correo"],
        "disciplina": request.args.get("deporte", ""),
        "horario": "Lunes a viernes",
        "tutor": "",
    }

    if request.method == "POST":
        # Leemos lo que escribió la persona; .strip() quita espacios al inicio y al final
        for campo in datos:
            datos[campo] = request.form.get(campo, "").strip()
        # Quitamos espacios dentro del teléfono (ej. "55 1234 5678")
        datos["telefono"] = datos["telefono"].replace(" ", "")

        errores = validar_inscripcion(datos)

        if len(errores) > 0:
            # Hay errores: los mandamos con flash y volvemos a mostrar
            # el formulario con lo que ya había escrito
            for error in errores:
                flash(error, "error")
        else:
            # Todo bien: guardamos en la base de datos
            deporte = buscar_deporte(datos["disciplina"])
            guardar_inscripcion(
                datos["nombre"],
                int(datos["edad"]),
                datos["telefono"],
                datos["correo"],
                deporte["nombre"],
                datos["horario"],
                datos["tutor"],
                session["usuario_id"],   # la inscripción queda en su cuenta
            )
            # Redirigimos a la confirmación. Así, si la persona recarga
            # la página, no se vuelve a enviar la inscripción.
            return redirect(url_for("inscripcion_lista", deporte=deporte["slug"]))

    return render_template("inscripcion.html", datos=datos, deportes=DEPORTES, horarios=HORARIOS)


# Confirmación después de inscribirse
@app.route("/inscripcion/lista")
def inscripcion_lista():
    deporte = buscar_deporte(request.args.get("deporte", ""))
    if deporte is None:
        return redirect(url_for("inscripcion"))
    return render_template("inscripcion_lista.html", deporte=deporte)


# ===== Administrador =====

# ---------- Anuncios del panel ----------

def datos_vacios_anuncio():
    """Valores iniciales del formulario "Crear anuncio": la fecha es hoy."""
    return {
        "titulo": "",
        "mensaje": "",
        "tipo": "Aviso",
        "fecha": datetime.now().strftime("%Y-%m-%d"),
    }


def leer_formulario_anuncio():
    """Lee el formulario; .strip() quita espacios al inicio y al final."""
    return {
        "titulo": request.form.get("titulo", "").strip(),
        "mensaje": request.form.get("mensaje", "").strip(),
        "tipo": request.form.get("tipo", "").strip(),
        "fecha": request.form.get("fecha", "").strip(),
    }


def validar_anuncio(datos):
    """Revisa los datos del anuncio. Regresa un diccionario con un error
    por campo, por ejemplo {"titulo": "El título debe tener..."}.
    Si el diccionario está vacío, todo está bien.
    Esta revisión es la que cuenta: la del navegador (JavaScript) solo ayuda."""
    errores = {}

    if len(datos["titulo"]) < 3 or len(datos["titulo"]) > 80:
        errores["titulo"] = "El título debe tener entre 3 y 80 caracteres."

    if len(datos["mensaje"]) < 10 or len(datos["mensaje"]) > 400:
        errores["mensaje"] = "El mensaje debe tener entre 10 y 400 caracteres."

    if datos["tipo"] not in TIPOS_ANUNCIO:
        errores["tipo"] = "Elige uno de los tipos de la lista."

    # strptime marca error si la fecha no existe (ej. 2026-02-30) o tiene otro formato
    try:
        datetime.strptime(datos["fecha"], "%Y-%m-%d")
    except ValueError:
        errores["fecha"] = "Escribe una fecha válida."

    return errores


def mostrar_panel(datos_anuncio=None, errores=None, editando=None, estado=200):
    """Arma el panel del administrador.
        datos_anuncio -> lo que va escrito en el formulario de anuncios
        errores       -> errores de ese formulario (uno por campo)
        editando      -> el anuncio que se está editando (o None si es uno nuevo)
        estado        -> código de respuesta (400 si hubo errores)"""
    if datos_anuncio is None:
        datos_anuncio = datos_vacios_anuncio()
    if errores is None:
        errores = {}

    # Filtro por disciplina: viene en la dirección como ?disciplina=natacion
    filtro = request.args.get("disciplina", "")
    deporte = buscar_deporte(filtro)

    if deporte is None:
        filtro = ""
        filas = obtener_inscripciones()
    else:
        # En la base guardamos el nombre ("Natación"), no el slug
        filas = obtener_inscripciones(deporte["nombre"])

    # Pasamos la fecha de "2026-10-29 17:56:51" a "29/10/2026".
    # [8:10] toma los caracteres del 8 al 9 (el día), y así con el mes y el año.
    inscritos = []
    for fila in filas:
        fecha = fila["fecha_registro"]
        inscritos.append({
            "nombre": fila["nombre"],
            "edad": fila["edad"],
            "telefono": fila["telefono"],
            "disciplina": fila["disciplina"],
            "fecha": fecha[8:10] + "/" + fecha[5:7] + "/" + fecha[0:4],
        })

    return render_template(
        "admin_panel.html",
        inscritos=inscritos,
        deportes=DEPORTES,
        filtro=filtro,
        anuncios=obtener_anuncios(),
        datos_anuncio=datos_anuncio,
        errores=errores,
        editando=editando,
    ), estado


@app.route("/admin")
@login_requerido
def admin_panel():
    return mostrar_panel()


# methods=["POST"]: crear y eliminar SOLO se puede enviando el formulario,
# nunca abriendo una dirección (así un enlace no puede borrar nada por accidente).
@app.route("/admin/anuncios/crear", methods=["POST"])
@login_requerido
def crear_anuncio():
    datos = leer_formulario_anuncio()
    errores = validar_anuncio(datos)

    if len(errores) > 0:
        # Hay errores: no guardamos y volvemos a mostrar el formulario
        # con lo que ya había escrito y cada error junto a su campo
        return mostrar_panel(datos, errores, estado=400)

    id_nuevo = guardar_anuncio(datos["titulo"], datos["mensaje"], datos["tipo"], datos["fecha"])
    flash("¡Anuncio publicado!", "exito")
    # Anotamos cuál se acaba de publicar para que su página haga la animación
    session["recien_publicado"] = id_nuevo
    # Redirigimos (POST-redirect-GET): si recargan, no se publica dos veces
    return redirect(url_for("aviso_detalle", id_anuncio=id_nuevo))


@app.route("/admin/anuncios/<int:id_anuncio>/editar", methods=["GET", "POST"])
@login_requerido
def editar_anuncio(id_anuncio):
    anuncio = buscar_anuncio(id_anuncio)
    if anuncio is None:
        abort(404)

    if request.method == "GET":
        # Mostramos el formulario ya lleno con los datos del anuncio
        datos = {
            "titulo": anuncio["titulo"],
            "mensaje": anuncio["mensaje"],
            "tipo": anuncio["tipo"],
            "fecha": anuncio["fecha"],
        }
        return mostrar_panel(datos, editando=anuncio)

    datos = leer_formulario_anuncio()
    errores = validar_anuncio(datos)
    if len(errores) > 0:
        return mostrar_panel(datos, errores, editando=anuncio, estado=400)

    actualizar_anuncio(id_anuncio, datos["titulo"], datos["mensaje"], datos["tipo"], datos["fecha"])
    flash("Anuncio actualizado.", "exito")
    return redirect(url_for("admin_panel") + "#anuncios")


@app.route("/admin/anuncios/<int:id_anuncio>/eliminar", methods=["POST"])
@login_requerido
def borrar_anuncio(id_anuncio):
    if buscar_anuncio(id_anuncio) is None:
        abort(404)
    eliminar_anuncio(id_anuncio)
    flash("Anuncio eliminado.", "exito")
    return redirect(url_for("admin_panel") + "#anuncios")


# Si un formulario llega sin el código CSRF (o con uno falso), lo rechazamos
@app.errorhandler(CSRFError)
def error_csrf(error):
    return render_template("csrf.html"), 400


# Página de error 404: se muestra cuando la dirección no existe
# (por ejemplo, un deporte que no está en la lista)
@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


# Esto solo se ejecuta cuando corremos "python app.py"
if __name__ == "__main__":
    # debug=True recarga la página sola cuando cambiamos el código
    app.run(debug=True)
