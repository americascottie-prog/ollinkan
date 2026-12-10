# Base de datos de Ollinkan con sqlite3 (viene con Python), en instance/ollinkan.db

import os
import sqlite3
from datetime import datetime

# werkzeug viene incluido con Flask: sirve para cifrar contraseñas
from werkzeug.security import generate_password_hash

# Ruta de la carpeta "instance" (junto a este archivo) y del archivo de la base
CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instance")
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
    columnas = []
    for fila in conexion.execute("PRAGMA table_info(inscripciones)"):
        columnas.append(fila["name"])
    if "id_usuario" not in columnas:
        conexion.execute("ALTER TABLE inscripciones ADD COLUMN id_usuario INTEGER")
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
    conexion.commit()
    conexion.close()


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


# ===== Anuncios =====
# Orden: del más reciente al más antiguo (fecha y luego id)

def guardar_anuncio(titulo, mensaje, tipo, fecha):
    """Guarda un anuncio nuevo (creado_en se llena solo) y regresa su id."""
    conexion = conectar()
    cursor = conexion.execute(
        "INSERT INTO anuncios (titulo, mensaje, tipo, fecha) VALUES (?, ?, ?, ?)",
        (titulo, mensaje, tipo, fecha),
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
