# Base de datos de Ollinkan con sqlite3 (viene con Python), en instance/ollinkan.db

import os
import sqlite3
import sys
from datetime import datetime

# werkzeug viene incluido con Flask: sirve para cifrar contraseñas
from werkzeug.security import generate_password_hash

# Ruta de la carpeta "instance" (junto a este archivo) y del archivo de la base.
# En el programa Ollinkan.exe (sys.frozen) la carpeta va junto al .exe,
# para que los datos se queden guardados al cerrarlo.
if getattr(sys, "frozen", False):
    CARPETA_BASE = os.path.dirname(sys.executable)
else:
    CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA = os.path.join(CARPETA_BASE, "instance")
RUTA_BD = os.path.join(CARPETA, "ollinkan.db")


def conectar():
    """Abre la base de datos y regresa la conexión."""
    conexion = sqlite3.connect(RUTA_BD)
    # Así cada fila se puede leer por nombre: fila["nombre"]
    conexion.row_factory = sqlite3.Row
    return conexion


def crear_tablas():
    """Crea la carpeta y la tabla si todavía no existen.
    Se llama una vez al iniciar la app (en app.py)."""
    os.makedirs(CARPETA, exist_ok=True)   # exist_ok: si ya existe, no pasa nada

    conexion = conectar()
    # IF NOT EXISTS: si la tabla ya existe, no la vuelve a crear (no se pierden datos)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS inscripciones (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre         TEXT    NOT NULL,
            edad           INTEGER NOT NULL,
            telefono       TEXT    NOT NULL,
            correo         TEXT,
            disciplina     TEXT    NOT NULL,
            horario        TEXT,
            tutor          TEXT,
            fecha_registro TEXT    NOT NULL,
            id_usuario     INTEGER
        )
    """)
    # Las bases de antes no tienen la columna id_usuario: se la agregamos sin borrar nada
    agregar_columna(conexion, "inscripciones", "id_usuario", "INTEGER")
    # Cuentas de las personas que se inscriben (la contraseña también va cifrada)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre        TEXT    NOT NULL,
            correo        TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            creado_en     TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)
    # Tabla de administradores. La contraseña NO se guarda tal cual:
    # se guarda su "hash", un texto cifrado del que no se puede sacar la original.
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS administradores (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario       TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL
        )
    """)
    # Anuncios del coach: fecha "AAAA-MM-DD"; creado_en se llena solo
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS anuncios (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo    TEXT    NOT NULL,
            mensaje   TEXT    NOT NULL,
            tipo      TEXT    NOT NULL,
            fecha     TEXT    NOT NULL,
            creado_en TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)
    # Deportes: antes estaban fijos en datos.py; ahora el admin los puede cambiar.
    # Las listas (beneficios, reglas, qué llevar) se guardan como texto, un renglón por cosa.
    # En que_llevar cada renglón es "nombre|icono" (ej. "Toalla|toalla.svg").
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS deportes (
            id                INTEGER PRIMARY KEY AUTOINCREMENT,
            slug              TEXT    NOT NULL UNIQUE,
            nombre            TEXT    NOT NULL,
            categoria         TEXT    NOT NULL,
            descripcion       TEXT    NOT NULL,
            descripcion_larga TEXT    NOT NULL,
            beneficios        TEXT    NOT NULL DEFAULT '',
            horario           TEXT    NOT NULL DEFAULT '',
            edades            TEXT    NOT NULL DEFAULT '',
            imagen            TEXT    NOT NULL DEFAULT '',
            que_llevar        TEXT    NOT NULL DEFAULT '',
            reglas            TEXT    NOT NULL DEFAULT '',
            credito_foto      TEXT    NOT NULL DEFAULT ''
        )
    """)
    # Eventos del Inicio: fecha "AAAA-MM-DD", hora "HH:MM".
    # id_autor: la cuenta del maestro que lo creó (vacío = lo creó el admin)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS eventos (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre   TEXT    NOT NULL,
            fecha    TEXT    NOT NULL,
            hora     TEXT    NOT NULL,
            id_autor INTEGER
        )
    """)
    # Columnas nuevas en tablas que ya existían (sin borrar nada):
    #   usuarios.rol      -> "usuario" o "maestro"
    #   usuarios.deporte  -> slug del deporte del maestro
    #   anuncios.id_autor -> cuenta del maestro que lo publicó (vacío = admin)
    agregar_columna(conexion, "usuarios", "rol", "TEXT NOT NULL DEFAULT 'usuario'")
    agregar_columna(conexion, "usuarios", "deporte", "TEXT")
    agregar_columna(conexion, "anuncios", "id_autor", "INTEGER")
    conexion.commit()
    conexion.close()


def agregar_columna(conexion, tabla, columna, tipo):
    """Agrega una columna a una tabla, solo si todavía no la tiene.
    (tabla, columna y tipo los escribimos nosotros, nunca vienen de la gente)"""
    columnas = []
    for fila in conexion.execute("PRAGMA table_info(" + tabla + ")"):
        columnas.append(fila["name"])
    if columna not in columnas:
        conexion.execute("ALTER TABLE " + tabla + " ADD COLUMN " + columna + " " + tipo)


def crear_administrador_inicial(usuario, password):
    """Si todavía no hay ningún administrador, crea el primero."""
    conexion = conectar()
    fila = conexion.execute("SELECT COUNT(*) AS total FROM administradores").fetchone()
    if fila["total"] == 0:
        conexion.execute(
            "INSERT INTO administradores (usuario, password_hash) VALUES (?, ?)",
            # El usuario se guarda en minúsculas (el login también lo pasa a minúsculas)
            (usuario.lower(), generate_password_hash(password)),
        )
        conexion.commit()
    conexion.close()


def buscar_administrador(usuario):
    """Regresa el administrador con ese usuario, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute(
        "SELECT * FROM administradores WHERE usuario = ?",
        (usuario,),
    ).fetchone()   # fetchone: trae una sola fila (o None)
    conexion.close()
    return fila


def guardar_inscripcion(nombre, edad, telefono, correo, disciplina, horario, tutor, id_usuario):
    """Guarda una inscripción nueva con la fecha y hora de este momento.
    id_usuario es la cuenta de la persona que se inscribe."""
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conexion = conectar()
    # Cada ? se llena con los valores como DATOS, no como SQL: así se evita la inyección SQL.
    # NUNCA pegar textos dentro de la consulta.
    conexion.execute(
        """
        INSERT INTO inscripciones
            (nombre, edad, telefono, correo, disciplina, horario, tutor, fecha_registro, id_usuario)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (nombre, edad, telefono, correo, disciplina, horario, tutor, fecha, id_usuario),
    )
    conexion.commit()   # commit confirma el cambio; sin esto no se guarda
    conexion.close()


def inscripciones_de_usuario(id_usuario):
    """Regresa las inscripciones de una cuenta, de la más nueva a la más vieja."""
    conexion = conectar()
    filas = conexion.execute(
        "SELECT * FROM inscripciones WHERE id_usuario = ? ORDER BY id DESC",
        (id_usuario,),
    ).fetchall()
    conexion.close()
    return filas


# ===== Cuentas de usuario =====

def crear_usuario(nombre, correo, password):
    """Guarda una cuenta nueva con la contraseña cifrada y regresa su id."""
    conexion = conectar()
    cursor = conexion.execute(
        "INSERT INTO usuarios (nombre, correo, password_hash) VALUES (?, ?, ?)",
        (nombre, correo, generate_password_hash(password)),
    )
    conexion.commit()
    id_nuevo = cursor.lastrowid
    conexion.close()
    return id_nuevo


def buscar_usuario(correo):
    """Regresa la cuenta con ese correo, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute(
        "SELECT * FROM usuarios WHERE correo = ?",
        (correo,),
    ).fetchone()
    conexion.close()
    return fila


def buscar_usuario_por_id(id_usuario):
    """Regresa la cuenta con ese id, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute("SELECT * FROM usuarios WHERE id = ?", (id_usuario,)).fetchone()
    conexion.close()
    return fila


def obtener_usuarios():
    """Todas las cuentas, en orden alfabético (para el panel del admin)."""
    conexion = conectar()
    filas = conexion.execute("SELECT * FROM usuarios ORDER BY nombre").fetchall()
    conexion.close()
    return filas


def cambiar_rol(id_usuario, rol, deporte):
    """Hace a una cuenta "maestro" de un deporte, o la regresa a "usuario"."""
    conexion = conectar()
    conexion.execute(
        "UPDATE usuarios SET rol = ?, deporte = ? WHERE id = ?",
        (rol, deporte, id_usuario),
    )
    conexion.commit()
    conexion.close()


# ===== Anuncios =====
# Orden: del más reciente al más antiguo (fecha y luego id)

def guardar_anuncio(titulo, mensaje, tipo, fecha, id_autor=None):
    """Guarda un anuncio nuevo (creado_en se llena solo) y regresa su id.
    id_autor: la cuenta del maestro que lo publica (None si es el admin)."""
    conexion = conectar()
    cursor = conexion.execute(
        "INSERT INTO anuncios (titulo, mensaje, tipo, fecha, id_autor) VALUES (?, ?, ?, ?, ?)",
        (titulo, mensaje, tipo, fecha, id_autor),
    )
    conexion.commit()
    id_nuevo = cursor.lastrowid   # el id que la base le dio al anuncio nuevo
    conexion.close()
    return id_nuevo


def obtener_anuncios(tipo="", limite=-1, saltar=0):
    """Regresa anuncios, del más reciente al más antiguo.
        tipo   -> si se da, solo los de ese tipo
        limite -> cuántos traer como máximo (-1 = todos)
        saltar -> cuántos brincarse (sirve para las páginas: 0, 10, 20...)"""
    conexion = conectar()
    if tipo == "":
        filas = conexion.execute(
            "SELECT * FROM anuncios ORDER BY fecha DESC, id DESC LIMIT ? OFFSET ?",
            (limite, saltar),
        ).fetchall()
    else:
        filas = conexion.execute(
            "SELECT * FROM anuncios WHERE tipo = ? ORDER BY fecha DESC, id DESC LIMIT ? OFFSET ?",
            (tipo, limite, saltar),
        ).fetchall()
    conexion.close()
    return filas


def contar_anuncios(tipo=""):
    """Cuántos anuncios hay (de un tipo, o de todos)."""
    conexion = conectar()
    if tipo == "":
        fila = conexion.execute("SELECT COUNT(*) AS total FROM anuncios").fetchone()
    else:
        fila = conexion.execute(
            "SELECT COUNT(*) AS total FROM anuncios WHERE tipo = ?",
            (tipo,),
        ).fetchone()
    conexion.close()
    return fila["total"]


def anuncios_de_autor(id_autor):
    """Los anuncios que publicó un maestro, del más reciente al más antiguo."""
    conexion = conectar()
    filas = conexion.execute(
        "SELECT * FROM anuncios WHERE id_autor = ? ORDER BY fecha DESC, id DESC",
        (id_autor,),
    ).fetchall()
    conexion.close()
    return filas


def buscar_anuncio(id_anuncio):
    """Regresa el anuncio con ese id, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute(
        "SELECT * FROM anuncios WHERE id = ?",
        (id_anuncio,),
    ).fetchone()
    conexion.close()
    return fila


def actualizar_anuncio(id_anuncio, titulo, mensaje, tipo, fecha):
    """Cambia los datos de un anuncio que ya existe."""
    conexion = conectar()
    conexion.execute(
        "UPDATE anuncios SET titulo = ?, mensaje = ?, tipo = ?, fecha = ? WHERE id = ?",
        (titulo, mensaje, tipo, fecha, id_anuncio),
    )
    conexion.commit()
    conexion.close()


def eliminar_anuncio(id_anuncio):
    """Borra un anuncio."""
    conexion = conectar()
    conexion.execute("DELETE FROM anuncios WHERE id = ?", (id_anuncio,))
    conexion.commit()
    conexion.close()


def obtener_inscripciones(disciplina=""):
    """Regresa las inscripciones, de la más nueva a la más vieja.
    Si se da una disciplina (ej. "Natación"), solo las de esa disciplina."""
    conexion = conectar()
    if disciplina == "":
        filas = conexion.execute(
            "SELECT * FROM inscripciones ORDER BY id DESC"
        ).fetchall()   # fetchall: trae todas las filas
    else:
        filas = conexion.execute(
            "SELECT * FROM inscripciones WHERE disciplina = ? ORDER BY id DESC",
            (disciplina,),
        ).fetchall()
    conexion.close()
    return filas


# ===== Deportes =====

def texto_a_lista(texto):
    """Convierte un texto con varios renglones en una lista (sin renglones vacíos)."""
    lista = []
    for renglon in texto.splitlines():
        if renglon.strip() != "":
            lista.append(renglon.strip())
    return lista


def fila_a_deporte(fila):
    """Convierte una fila de la tabla en un diccionario como los de datos.py,
    con las listas ya separadas. Así las plantillas no cambian."""
    deporte = dict(fila)
    deporte["beneficios"] = texto_a_lista(fila["beneficios"])
    deporte["reglas"] = texto_a_lista(fila["reglas"])
    # "Toalla|toalla.svg" -> {"nombre": "Toalla", "icono": "toalla.svg"}
    deporte["que_llevar"] = []
    for renglon in texto_a_lista(fila["que_llevar"]):
        partes = renglon.split("|")
        icono = "palomita.svg"
        if len(partes) > 1:
            icono = partes[1]
        deporte["que_llevar"].append({"nombre": partes[0], "icono": icono})
    return deporte


def llenar_deportes_iniciales(deportes):
    """Si la tabla de deportes está vacía, la llena con los de datos.py.
    Solo pasa la primera vez; después manda lo que guarde el admin."""
    conexion = conectar()
    fila = conexion.execute("SELECT COUNT(*) AS total FROM deportes").fetchone()
    if fila["total"] == 0:
        for d in deportes:
            # Las listas se juntan con saltos de línea ("\n")
            renglones = []
            for cosa in d["que_llevar"]:
                renglones.append(cosa["nombre"] + "|" + cosa["icono"])
            conexion.execute(
                """
                INSERT INTO deportes (slug, nombre, categoria, descripcion, descripcion_larga,
                    beneficios, horario, edades, imagen, que_llevar, reglas, credito_foto)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (d["slug"], d["nombre"], d["categoria"], d["descripcion"], d["descripcion_larga"],
                 "\n".join(d["beneficios"]), d["horario"], d["edades"], d["imagen"],
                 "\n".join(renglones), "\n".join(d["reglas"]), d.get("credito_foto", "")),
            )
        conexion.commit()
    conexion.close()


def obtener_deportes():
    """Todos los deportes, en el orden en que se agregaron."""
    conexion = conectar()
    filas = conexion.execute("SELECT * FROM deportes ORDER BY id").fetchall()
    conexion.close()
    lista = []
    for fila in filas:
        lista.append(fila_a_deporte(fila))
    return lista


def contar_deportes():
    """Cuántos deportes hay (el admin puede agregar o quitar)."""
    conexion = conectar()
    total = conexion.execute("SELECT COUNT(*) FROM deportes").fetchone()[0]
    conexion.close()
    return total


def buscar_deporte(slug):
    """Regresa el deporte con ese slug, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute("SELECT * FROM deportes WHERE slug = ?", (slug,)).fetchone()
    conexion.close()
    if fila is None:
        return None
    return fila_a_deporte(fila)


def guardar_deporte(slug, datos):
    """Agrega un deporte nuevo. datos trae los campos del formulario del admin
    (las listas como texto, un renglón por cosa)."""
    conexion = conectar()
    conexion.execute(
        """
        INSERT INTO deportes (slug, nombre, categoria, descripcion, descripcion_larga,
            beneficios, horario, edades, imagen, que_llevar, reglas, credito_foto)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (slug, datos["nombre"], datos["categoria"], datos["descripcion"], datos["descripcion_larga"],
         datos["beneficios"], datos["horario"], datos["edades"], datos["imagen"],
         datos["que_llevar"], datos["reglas"], datos["credito_foto"]),
    )
    conexion.commit()
    conexion.close()


def actualizar_deporte(slug, datos):
    """Cambia los datos de un deporte (el slug no cambia: es su dirección)."""
    conexion = conectar()
    conexion.execute(
        """
        UPDATE deportes SET nombre = ?, categoria = ?, descripcion = ?, descripcion_larga = ?,
            beneficios = ?, horario = ?, edades = ?, imagen = ?, que_llevar = ?, reglas = ?,
            credito_foto = ?
        WHERE slug = ?
        """,
        (datos["nombre"], datos["categoria"], datos["descripcion"], datos["descripcion_larga"],
         datos["beneficios"], datos["horario"], datos["edades"], datos["imagen"],
         datos["que_llevar"], datos["reglas"], datos["credito_foto"], slug),
    )
    conexion.commit()
    conexion.close()


def cambiar_horario(slug, horario):
    """Lo único que un maestro puede cambiar de su deporte: el horario."""
    conexion = conectar()
    conexion.execute("UPDATE deportes SET horario = ? WHERE slug = ?", (horario, slug))
    conexion.commit()
    conexion.close()


def eliminar_deporte(slug):
    """Borra un deporte. Sus maestros vuelven a ser usuarios normales."""
    conexion = conectar()
    conexion.execute("DELETE FROM deportes WHERE slug = ?", (slug,))
    conexion.execute(
        "UPDATE usuarios SET rol = 'usuario', deporte = NULL WHERE deporte = ?",
        (slug,),
    )
    conexion.commit()
    conexion.close()


# ===== Eventos =====

def guardar_evento(nombre, fecha, hora, id_autor=None):
    """Guarda un evento. id_autor: el maestro que lo crea (None si es el admin)."""
    conexion = conectar()
    conexion.execute(
        "INSERT INTO eventos (nombre, fecha, hora, id_autor) VALUES (?, ?, ?, ?)",
        (nombre, fecha, hora, id_autor),
    )
    conexion.commit()
    conexion.close()


def eventos_proximos(hoy, limite=-1):
    """Los eventos de hoy en adelante, del más cercano al más lejano.
    hoy es un texto "AAAA-MM-DD" (como las fechas se guardan así, se pueden comparar)."""
    conexion = conectar()
    filas = conexion.execute(
        "SELECT * FROM eventos WHERE fecha >= ? ORDER BY fecha, hora LIMIT ?",
        (hoy, limite),
    ).fetchall()
    conexion.close()
    return filas


def obtener_eventos(id_autor=None):
    """Todos los eventos (para el admin), o solo los de un maestro."""
    conexion = conectar()
    if id_autor is None:
        filas = conexion.execute("SELECT * FROM eventos ORDER BY fecha DESC, hora").fetchall()
    else:
        filas = conexion.execute(
            "SELECT * FROM eventos WHERE id_autor = ? ORDER BY fecha DESC, hora",
            (id_autor,),
        ).fetchall()
    conexion.close()
    return filas


def buscar_evento(id_evento):
    """Regresa el evento con ese id, o None si no existe."""
    conexion = conectar()
    fila = conexion.execute("SELECT * FROM eventos WHERE id = ?", (id_evento,)).fetchone()
    conexion.close()
    return fila


def eliminar_evento(id_evento):
    """Borra un evento."""
    conexion = conectar()
    conexion.execute("DELETE FROM eventos WHERE id = ?", (id_evento,))
    conexion.commit()
    conexion.close()
