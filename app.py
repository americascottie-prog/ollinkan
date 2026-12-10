# Ollinkan: página web del Deportivo Tepalcates
# Promueve las actividades deportivas como prevención de adicciones.

# os sirve para revisar si un archivo existe (viene incluido con Python)
import os

# sys, threading y webbrowser: para el programa Ollinkan.exe (vienen con Python)
import sys
import threading
import webbrowser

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

# datos.py: los deportes iniciales (se copian a la base la primera vez), filtros y test
from datos import DEPORTES, FILTROS, PREGUNTAS, POR_CONFIRMAR

# El contenido de las páginas de las tarjetas del Inicio está en contenido.py
from contenido import PAGINA_SALUD, PAGINA_PREVENCION, PAGINA_TEPALCATES

# Las funciones de la base de datos están en database.py
from database import (crear_tablas, guardar_inscripcion, crear_administrador_inicial,
                      buscar_administrador, obtener_inscripciones,
                      crear_usuario, buscar_usuario, inscripciones_de_usuario,
                      buscar_usuario_por_id, obtener_usuarios, cambiar_rol,
                      guardar_anuncio, obtener_anuncios, contar_anuncios, anuncios_de_autor,
                      buscar_anuncio, actualizar_anuncio, eliminar_anuncio,
                      llenar_deportes_iniciales, obtener_deportes, buscar_deporte,
                      guardar_deporte, actualizar_deporte, cambiar_horario, eliminar_deporte,
                      guardar_evento, eventos_proximos, obtener_eventos, buscar_evento,
                      eliminar_evento, contar_deportes)

# Creamos la aplicación
app = Flask(__name__)

# Clave que firma la sesión; en internet se debe poner la variable de entorno SECRET_KEY
app.secret_key = os.environ.get("SECRET_KEY", "solo-para-desarrollo-ollinkan")

# CSRF: cada formulario POST lleva un código secreto; sin él, Flask-WTF lo rechaza.
# TIME_LIMIT None: el código dura toda la sesión.
app.config["WTF_CSRF_TIME_LIMIT"] = None
csrf = CSRFProtect(app)

# Las fotos que sube el admin pueden pesar máximo 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

def preparar_base_de_datos():
    """Crea las tablas y el primer administrador si faltan (si ya existen, no cambia nada)."""
    crear_tablas()
    # La primera vez, los deportes de datos.py se copian a la base
    llenar_deportes_iniciales(DEPORTES)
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

# Las 4 tarjetas del Inicio. "enlace" es la ruta; "clave" + "Titulo"/"Frase" son sus textos en idiomas.js
TARJETAS_INICIO = [
    {"titulo": "Mejora tu salud", "frase": "Tu cuerpo también merece atención.",
     "color": "#B5176E", "icono": "salud.svg", "enlace": "salud", "clave": "salud"},
    {"titulo": "Previene adicciones", "frase": "El deporte te da fuerza, disciplina y nuevas metas.",
     "color": "#6D28D9", "icono": "escudo.svg", "enlace": "prevencion", "clave": "prevencion"},
    {"titulo": "Disfruta el deporte", "frase": "disciplinas para elegir en tu deportivo.", "numero": True,
     "color": "#0E7490", "icono": "ondas.svg", "enlace": "deportes", "clave": "disfruta"},
    {"titulo": "Conoce el Tepalcates", "frase": "Un espacio para crecer, compartir y lograr más.",
     "color": "#A21CAF", "icono": "ubicacion.svg", "enlace": "tepalcates", "clave": "tepalcates"},
]

# Meses cortos para el cuadrito de fecha de los eventos ("nov").
# idiomas.js los traduce con las claves "mesEne", "mesFeb"...
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun",
                "jul", "ago", "sep", "oct", "nov", "dic"]

# Colores de los cuadritos de fecha: se van turnando
COLORES_EVENTO = ["#6D28D9", "#B5176E", "#1D5FD6"]


def preparar_eventos(filas):
    """Convierte los eventos de la base en lo que necesita la plantilla:
    día ("08"), mes corto ("nov"), hora y un color."""
    eventos = []
    numero = 0
    for fila in filas:
        mes = int(fila["fecha"][5:7])          # "2026-11-08" -> 11
        eventos.append({
            "id": fila["id"],
            "nombre": fila["nombre"],
            "fecha": fila["fecha"],
            "dia": fila["fecha"][8:10],
            "mes": MESES_CORTOS[mes - 1],
            "hora": fila["hora"] + " h",
            "color": COLORES_EVENTO[numero % len(COLORES_EVENTO)],
            "id_autor": fila["id_autor"],
        })
        numero = numero + 1
    return eventos


def hoy_texto():
    """La fecha de hoy como "AAAA-MM-DD"."""
    return datetime.now().strftime("%Y-%m-%d")


# ===== Páginas de las tarjetas de color del Inicio =====
# Su contenido está en contenido.py; usan info.html (2) y galeria.html (1)

@app.route("/salud")
def salud():
    return render_template("info.html", pagina=PAGINA_SALUD)


@app.route("/prevencion")
def prevencion():
    return render_template("info.html", pagina=PAGINA_PREVENCION)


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
        # Los 3 eventos más cercanos (de hoy en adelante)
        eventos=preparar_eventos(eventos_proximos(hoy_texto(), limite=3)),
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
        for deporte in obtener_deportes():
            if deporte["categoria"] == categoria:
                lista.append(deporte)
    else:
        # Sin filtro (o con uno que no existe) mostramos todos
        tipo = ""
        lista = obtener_deportes()

    return render_template("deportes.html", deportes=lista, tipo_actual=tipo)


# Detalle de un deporte: /deportes/natacion
# Una sola plantilla sirve para todos los deportes.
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
    deportes = obtener_deportes()
    puntos = {}
    for deporte in deportes:
        puntos[deporte["slug"]] = 0

    # 2. Sumamos los puntos de cada respuesta
    for pregunta in PREGUNTAS:
        opcion = buscar_opcion(pregunta, respuestas[pregunta["clave"]])
        for slug in opcion["puntos"]:
            # Si el admin borró ese deporte, ya no cuenta
            if slug in puntos:
                puntos[slug] = puntos[slug] + opcion["puntos"][slug]

    # 3. Ordenamos los deportes de más a menos puntos.
    #    Esta función le dice a sorted() con qué número comparar cada deporte.
    def puntos_del_deporte(deporte):
        return puntos[deporte["slug"]]

    # De mayor a menor; en un empate se respeta el orden de la lista
    ordenados = sorted(deportes, key=puntos_del_deporte, reverse=True)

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


def maestro_actual():
    """Si quien inició sesión es maestro, regresa su cuenta; si no, None.
    Se revisa en la base cada vez: si el admin le quita el permiso, se nota enseguida."""
    if "usuario_id" not in session:
        return None
    usuario = buscar_usuario_por_id(session["usuario_id"])
    if usuario is None or usuario["rol"] != "maestro":
        return None
    return usuario


# Así base.html sabe si mostrar "Mi panel" en el menú
@app.context_processor
def datos_para_el_menu():
    # total_deportes: así "11 disciplinas" cambia solo si el admin agrega o quita un deporte
    return {"es_maestro": maestro_actual() is not None, "total_deportes": contar_deportes()}


def maestro_requerido(funcion):
    """Decorador @maestro_requerido: solo deja pasar a una cuenta con rol de maestro."""
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        if maestro_actual() is None:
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

    return render_template("inscripcion.html", datos=datos, deportes=obtener_deportes(), horarios=HORARIOS)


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
        deportes=obtener_deportes(),
        eventos=preparar_eventos(obtener_eventos()),
        usuarios=obtener_usuarios(),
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


# ---------- Deportes del panel (admin) ----------

# Letras con acento -> sin acento, para armar el slug ("Básquetbol" -> "basquetbol")
SIN_ACENTOS = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u", "ñ": "n"}

# Tipos de foto que se aceptan
EXTENSIONES_FOTO = ["jpg", "jpeg", "png", "webp"]


def hacer_slug(nombre):
    """Convierte un nombre en un slug para la dirección: "Tocho bandera" -> "tocho-bandera"."""
    slug = ""
    for letra in nombre.lower():
        letra = SIN_ACENTOS.get(letra, letra)
        if letra.isalnum() and letra.isascii():
            slug = slug + letra
        elif not slug.endswith("-"):
            slug = slug + "-"        # espacios y signos se vuelven un guion
    return slug.strip("-")


def es_imagen(archivo):
    """Revisa los primeros bytes del archivo para saber si de verdad es una foto
    (JPG, PNG o WEBP), no solo por su nombre."""
    inicio = archivo.read(12)
    archivo.seek(0)                  # regresamos al principio para poder guardarlo después
    if inicio[:3] == b"\xff\xd8\xff":
        return True                  # JPG
    if inicio[:8] == b"\x89PNG\r\n\x1a\n":
        return True                  # PNG
    if inicio[:4] == b"RIFF" and inicio[8:12] == b"WEBP":
        return True                  # WEBP
    return False


def leer_formulario_deporte():
    """Lee el formulario de un deporte; .strip() quita espacios al inicio y al final."""
    datos = {}
    for campo in ["nombre", "categoria", "descripcion", "descripcion_larga", "beneficios",
                  "horario", "edades", "que_llevar", "reglas", "credito_foto"]:
        datos[campo] = request.form.get(campo, "").strip()
    return datos


def validar_deporte(datos, slug_nuevo=None):
    """Revisa el formulario del deporte. Regresa un diccionario con un error por campo.
    slug_nuevo: solo al agregar, para revisar que no exista otro igual."""
    errores = {}
    if len(datos["nombre"]) < 2 or len(datos["nombre"]) > 40:
        errores["nombre"] = "El nombre debe tener entre 2 y 40 caracteres."
    elif slug_nuevo is not None and (slug_nuevo == "" or buscar_deporte(slug_nuevo) is not None):
        errores["nombre"] = "Ya existe un deporte con ese nombre."
    if datos["categoria"] not in FILTROS.values():
        errores["categoria"] = "Elige una categoría de la lista."
    if len(datos["descripcion"]) < 10 or len(datos["descripcion"]) > 120:
        errores["descripcion"] = "La descripción corta debe tener entre 10 y 120 caracteres."
    if len(datos["descripcion_larga"]) < 10 or len(datos["descripcion_larga"]) > 600:
        errores["descripcion_larga"] = "La descripción debe tener entre 10 y 600 caracteres."
    for campo in ["beneficios", "que_llevar", "reglas"]:
        if len(datos[campo]) > 800:
            errores[campo] = "Escribe máximo 800 caracteres."
    for campo in ["horario", "edades", "credito_foto"]:
        if len(datos[campo]) > 150:
            errores[campo] = "Escribe máximo 150 caracteres."
    # La foto es opcional; si mandan una, revisamos que sea una foto de verdad
    foto = request.files.get("foto")
    if foto and foto.filename != "":
        extension = foto.filename.rsplit(".", 1)[-1].lower()
        if extension not in EXTENSIONES_FOTO or not es_imagen(foto):
            errores["foto"] = "La foto debe ser JPG, PNG o WEBP."
    return errores


def guardar_foto(slug, imagen_anterior):
    """Si el admin subió una foto, la guarda como static/img/deportes/<slug>.<extensión>
    y regresa su ruta. Si no subió ninguna, regresa la que ya tenía."""
    foto = request.files.get("foto")
    if not foto or foto.filename == "":
        return imagen_anterior
    extension = foto.filename.rsplit(".", 1)[-1].lower()
    if extension == "jpeg":
        extension = "jpg"
    nueva = "deportes/" + slug + "." + extension
    # Si la foto anterior tenía otra extensión, la borramos para no dejar basura
    if imagen_anterior != "" and imagen_anterior != nueva and existe_imagen(imagen_anterior):
        os.remove(os.path.join(app.static_folder, "img", imagen_anterior))
    foto.save(os.path.join(app.static_folder, "img", nueva))
    return nueva


def lista_a_texto(lista):
    """Lo contrario de texto_a_lista: une la lista en renglones para el formulario."""
    return "\n".join(lista)


def que_llevar_con_iconos(texto, deporte):
    """En el formulario "Qué llevar" solo se escriben nombres, un renglón por cosa.
    Si una cosa ya existía, conserva su icono; si es nueva, lleva la palomita."""
    iconos = {}
    if deporte is not None:
        for cosa in deporte["que_llevar"]:
            iconos[cosa["nombre"]] = cosa["icono"]
    renglones = []
    for renglon in texto.splitlines():
        nombre = renglon.strip().replace("|", "")
        if nombre != "":
            renglones.append(nombre + "|" + iconos.get(nombre, "palomita.svg"))
    return "\n".join(renglones)


def completar_deporte(datos, deporte):
    """Prepara los datos antes de guardarlos: lo vacío dice "[POR CONFIRMAR]"."""
    for campo in ["horario", "edades", "reglas"]:
        if datos[campo] == "":
            datos[campo] = POR_CONFIRMAR
    if datos["que_llevar"] == "":
        datos["que_llevar"] = POR_CONFIRMAR + "|pregunta.svg"
    else:
        datos["que_llevar"] = que_llevar_con_iconos(datos["que_llevar"], deporte)
    return datos


@app.route("/admin/deportes/nuevo", methods=["GET", "POST"])
@login_requerido
def nuevo_deporte():
    datos = {"nombre": "", "categoria": "Combate", "descripcion": "", "descripcion_larga": "",
             "beneficios": "", "horario": "", "edades": "", "que_llevar": "", "reglas": "",
             "credito_foto": ""}
    errores = {}
    if request.method == "POST":
        datos = leer_formulario_deporte()
        slug = hacer_slug(datos["nombre"])
        errores = validar_deporte(datos, slug_nuevo=slug)
        if len(errores) == 0:
            datos = completar_deporte(datos, None)
            datos["imagen"] = guardar_foto(slug, "")
            if datos["imagen"] == "":
                datos["imagen"] = "deportes/" + slug + ".jpg"   # se ve rayada hasta que suban la foto
            guardar_deporte(slug, datos)
            flash("Deporte agregado.", "exito")
            return redirect(url_for("admin_panel") + "#deportes")
    return render_template("admin_deporte.html", datos=datos, errores=errores,
                           deporte=None, categorias=FILTROS.values()), (400 if errores else 200)


@app.route("/admin/deportes/<slug>/editar", methods=["GET", "POST"])
@login_requerido
def editar_deporte(slug):
    deporte = buscar_deporte(slug)
    if deporte is None:
        abort(404)
    errores = {}
    if request.method == "GET":
        # El formulario sale lleno; las listas van un renglón por cosa
        datos = dict(deporte)
        datos["beneficios"] = lista_a_texto(deporte["beneficios"])
        datos["reglas"] = lista_a_texto(deporte["reglas"])
        nombres = []
        for cosa in deporte["que_llevar"]:
            nombres.append(cosa["nombre"])
        datos["que_llevar"] = lista_a_texto(nombres)
    else:
        datos = leer_formulario_deporte()
        errores = validar_deporte(datos)
        if len(errores) == 0:
            datos = completar_deporte(datos, deporte)
            datos["imagen"] = guardar_foto(slug, deporte["imagen"])
            actualizar_deporte(slug, datos)
            flash("Deporte actualizado.", "exito")
            return redirect(url_for("admin_panel") + "#deportes")
    return render_template("admin_deporte.html", datos=datos, errores=errores,
                           deporte=deporte, categorias=FILTROS.values()), (400 if errores else 200)


@app.route("/admin/deportes/<slug>/eliminar", methods=["POST"])
@login_requerido
def borrar_deporte(slug):
    if buscar_deporte(slug) is None:
        abort(404)
    eliminar_deporte(slug)
    flash("Deporte eliminado.", "exito")
    return redirect(url_for("admin_panel") + "#deportes")


# ---------- Eventos (admin y maestros) ----------

def validar_evento(nombre, fecha, hora):
    """Revisa un evento nuevo. Regresa una lista de errores (vacía si está bien)."""
    errores = []
    if len(nombre) < 3 or len(nombre) > 60:
        errores.append("El nombre del evento debe tener entre 3 y 60 caracteres.")
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        errores.append("Escribe una fecha válida para el evento.")
    try:
        datetime.strptime(hora, "%H:%M")
    except ValueError:
        errores.append("Escribe una hora válida para el evento.")
    return errores


def crear_evento_del_formulario(id_autor):
    """Lee el formulario de evento y, si está bien, lo guarda. Regresa True si se guardó."""
    nombre = request.form.get("nombre", "").strip()
    fecha = request.form.get("fecha", "").strip()
    hora = request.form.get("hora", "").strip()
    errores = validar_evento(nombre, fecha, hora)
    for error in errores:
        flash(error, "error")
    if len(errores) > 0:
        return False
    guardar_evento(nombre, fecha, hora, id_autor)
    flash("Evento creado.", "exito")
    return True


@app.route("/admin/eventos/crear", methods=["POST"])
@login_requerido
def crear_evento():
    crear_evento_del_formulario(None)
    return redirect(url_for("admin_panel") + "#eventos")


@app.route("/admin/eventos/<int:id_evento>/eliminar", methods=["POST"])
@login_requerido
def borrar_evento(id_evento):
    if buscar_evento(id_evento) is None:
        abort(404)
    eliminar_evento(id_evento)
    flash("Evento eliminado.", "exito")
    return redirect(url_for("admin_panel") + "#eventos")


# ---------- Usuarios y maestros (admin) ----------

@app.route("/admin/usuarios/<int:id_usuario>/rol", methods=["POST"])
@login_requerido
def cambiar_rol_usuario(id_usuario):
    if buscar_usuario_por_id(id_usuario) is None:
        abort(404)
    rol = request.form.get("rol", "")
    deporte = request.form.get("deporte", "")
    if rol == "maestro":
        # Un maestro siempre es de un deporte que exista
        if buscar_deporte(deporte) is None:
            flash("Elige el deporte del maestro.", "error")
            return redirect(url_for("admin_panel") + "#usuarios")
        cambiar_rol(id_usuario, "maestro", deporte)
        flash("Ahora es maestro.", "exito")
    else:
        cambiar_rol(id_usuario, "usuario", None)
        flash("Ahora es usuario normal.", "exito")
    return redirect(url_for("admin_panel") + "#usuarios")


# ===== Panel del maestro =====
# Un maestro solo puede: cambiar el horario de SU deporte, publicar avisos
# y crear eventos (y borrar los suyos). Nada más.

@app.route("/maestro")
@maestro_requerido
def maestro_panel():
    maestro = maestro_actual()
    return render_template(
        "maestro_panel.html",
        maestro=maestro,
        deporte=buscar_deporte(maestro["deporte"]),
        avisos=anuncios_de_autor(maestro["id"]),
        eventos=preparar_eventos(obtener_eventos(maestro["id"])),
        datos_anuncio=datos_vacios_anuncio(),
    )


@app.route("/maestro/horario", methods=["POST"])
@maestro_requerido
def maestro_horario():
    maestro = maestro_actual()
    horario = request.form.get("horario", "").strip()
    if len(horario) < 3 or len(horario) > 150:
        flash("El horario debe tener entre 3 y 150 caracteres.", "error")
    else:
        # Solo el deporte del maestro: el slug sale de su cuenta, no del formulario
        cambiar_horario(maestro["deporte"], horario)
        flash("Horario actualizado.", "exito")
    return redirect(url_for("maestro_panel"))


@app.route("/maestro/avisos/crear", methods=["POST"])
@maestro_requerido
def maestro_crear_aviso():
    maestro = maestro_actual()
    datos = leer_formulario_anuncio()
    errores = validar_anuncio(datos)
    if len(errores) > 0:
        for campo in errores:
            flash(errores[campo], "error")
        return redirect(url_for("maestro_panel"))
    id_nuevo = guardar_anuncio(datos["titulo"], datos["mensaje"], datos["tipo"],
                               datos["fecha"], maestro["id"])
    flash("¡Anuncio publicado!", "exito")
    session["recien_publicado"] = id_nuevo
    return redirect(url_for("aviso_detalle", id_anuncio=id_nuevo))


@app.route("/maestro/avisos/<int:id_anuncio>/eliminar", methods=["POST"])
@maestro_requerido
def maestro_borrar_aviso(id_anuncio):
    anuncio = buscar_anuncio(id_anuncio)
    # Solo puede borrar SUS avisos
    if anuncio is None or anuncio["id_autor"] != maestro_actual()["id"]:
        abort(404)
    eliminar_anuncio(id_anuncio)
    flash("Anuncio eliminado.", "exito")
    return redirect(url_for("maestro_panel"))


@app.route("/maestro/eventos/crear", methods=["POST"])
@maestro_requerido
def maestro_crear_evento():
    crear_evento_del_formulario(maestro_actual()["id"])
    return redirect(url_for("maestro_panel"))


@app.route("/maestro/eventos/<int:id_evento>/eliminar", methods=["POST"])
@maestro_requerido
def maestro_borrar_evento(id_evento):
    evento = buscar_evento(id_evento)
    # Solo puede borrar SUS eventos
    if evento is None or evento["id_autor"] != maestro_actual()["id"]:
        abort(404)
    eliminar_evento(id_evento)
    flash("Evento eliminado.", "exito")
    return redirect(url_for("maestro_panel"))


# Si la foto pesa más de 5 MB, Flask la rechaza antes de leerla
@app.errorhandler(413)
def foto_muy_grande(error):
    flash("La foto pesa demasiado: el máximo es 5 MB.", "error")
    return redirect(url_for("admin_panel") + "#deportes")


# Si un formulario llega sin el código CSRF (o con uno falso), lo rechazamos
@app.errorhandler(CSRFError)
def error_csrf(error):
    return render_template("csrf.html"), 400


# Página de error 404: se muestra cuando la dirección no existe
# (por ejemplo, un deporte que no está en la lista)
@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


# Esto solo se ejecuta cuando corremos "python app.py" o abrimos Ollinkan.exe
if __name__ == "__main__":
    # sys.frozen existe solo dentro del programa Ollinkan.exe (hecho con PyInstaller)
    if getattr(sys, "frozen", False):
        # El puerto es 5000; se puede cambiar con la variable de entorno PUERTO
        puerto = int(os.environ.get("PUERTO", "5000"))
        direccion = "http://127.0.0.1:%d" % puerto
        print("Ollinkan está abierto en " + direccion)
        print("Para apagar la página, cierra esta ventana.")
        # Abrimos el navegador 1.5 segundos después, cuando el servidor ya está listo
        threading.Timer(1.5, lambda: webbrowser.open(direccion)).start()
        app.run(port=puerto)
    else:
        # debug=True recarga la página sola cuando cambiamos el código
        app.run(debug=True)
