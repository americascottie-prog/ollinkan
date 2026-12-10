# Pruebas automáticas de Ollinkan.
#
# Se usa unittest, que ya viene con Python (no hay que instalar nada).
# Para correrlas, desde la carpeta del proyecto:
#
#     python -m unittest -v
#
# Las pruebas NO tocan la base de datos real (instance/ollinkan.db):
# cada prueba usa una base nueva y vacía en una carpeta temporal.

import io
import os
import re
import shutil
import sys
import tempfile
import unittest

# Para poder importar app.py, que está en la carpeta de arriba
CARPETA_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CARPETA_PROYECTO)

import database

# Antes de importar la app, apuntamos la base a una carpeta temporal
# (al importarse, app.py prepara la base de datos).
CARPETA_TEMPORAL = tempfile.mkdtemp(prefix="ollinkan_pruebas_")
database.CARPETA = CARPETA_TEMPORAL
database.RUTA_BD = os.path.join(CARPETA_TEMPORAL, "inicio.db")

import app as aplicacion
from datos import DEPORTES, PREGUNTAS

app = aplicacion.app

# Datos de un anuncio que sí es válido (las pruebas cambian un campo a la vez)
ANUNCIO_VALIDO = {
    "titulo": "Cambio en el horario de fútbol",
    "mensaje": "El sábado la clase de fútbol se adelanta una hora.",
    "tipo": "Cambio de horario",
    "fecha": "2026-09-18",
}


def tearDownModule():
    """Al terminar todas las pruebas, borramos la carpeta temporal."""
    shutil.rmtree(CARPETA_TEMPORAL, ignore_errors=True)


class PruebaBase(unittest.TestCase):
    """Lo que comparten todas las pruebas: una base de datos nueva y un 'navegador' de prueba."""

    def setUp(self):
        # Una base nueva para cada prueba: así una prueba no afecta a otra
        self.ruta_bd = os.path.join(CARPETA_TEMPORAL, "prueba_%s.db" % self.id().split(".")[-1])
        if os.path.exists(self.ruta_bd):
            os.remove(self.ruta_bd)
        database.RUTA_BD = self.ruta_bd
        aplicacion.preparar_base_de_datos()   # crea las tablas y el administrador
        # test_client() es un navegador falso que hace peticiones a la app
        self.cliente = app.test_client()

    def token(self, url):
        """Abre una página y regresa el código CSRF de su formulario."""
        html = self.cliente.get(url).get_data(as_text=True)
        encontrado = re.search(r'name="csrf_token" value="([^"]+)"', html)
        self.assertIsNotNone(encontrado, "La página %s no tiene código CSRF" % url)
        return encontrado.group(1)

    def iniciar_sesion(self):
        """Entra como administrador con el usuario de desarrollo (por el mismo /login)."""
        respuesta = self.cliente.post("/login", data={
            "csrf_token": self.token("/login"),
            "correo": "coach",
            "password": "tepalcates2026",
        })
        self.assertEqual(respuesta.status_code, 302)

    def registrar(self, correo="ana@correo.com", password="contrasena123", url="/registro"):
        """Crea una cuenta de prueba; al crearla ya queda con la sesión iniciada."""
        return self.cliente.post(url, data={
            "csrf_token": self.token("/registro"),
            "nombre": "Ana López",
            "correo": correo,
            "password": password,
            "confirmar": password,
        })

    def html(self, url):
        return self.cliente.get(url).get_data(as_text=True)


# ==========================================
# 1. Páginas públicas
# ==========================================

class PruebasPaginas(PruebaBase):

    def test_paginas_publicas_abren(self):
        for url in ["/", "/deportes", "/deportes/natacion", "/deportes/natacion/requisitos",
                    "/tu-deporte", "/avisos", "/salud",
                    "/prevencion", "/tepalcates", "/login", "/registro"]:
            with self.subTest(url=url):
                self.assertEqual(self.cliente.get(url).status_code, 200)

    def test_deportes_muestra_las_11_disciplinas(self):
        html = self.html("/deportes")
        self.assertEqual(html.count('class="tarjeta-deporte-nombre"'), 11)

    def test_filtro_de_deportes(self):
        html = self.html("/deportes?tipo=equipo")
        self.assertEqual(html.count('class="tarjeta-deporte-nombre"'), 4)

    def test_inicio_abre_directo(self):
        # Ya no hay bienvenida: "/" muestra el Inicio a la primera
        self.assertEqual(self.cliente.get("/").status_code, 200)
        self.assertEqual(self.cliente.get("/bienvenida").status_code, 404)

    def test_deporte_que_no_existe_da_404(self):
        self.assertEqual(self.cliente.get("/deportes/patinaje").status_code, 404)

    def test_credito_solo_en_fotos_prestadas(self):
        # La foto de Lima Lama viene de Wikimedia Commons y debe decir de quién es;
        # la de Natación es del deportivo y no lleva crédito
        self.assertIn('class="credito-foto"', self.html("/deportes/lima-lama"))
        self.assertNotIn('class="credito-foto"', self.html("/deportes/natacion"))


# ==========================================
# 2. Encuesta "Encuentra tu deporte"
# ==========================================

class PruebasEncuesta(PruebaBase):

    def test_hay_al_menos_10_preguntas(self):
        self.assertGreaterEqual(len(PREGUNTAS), 10)

    def test_recomienda_maximo_4_deportes(self):
        respuestas = {p["clave"]: p["opciones"][0]["valor"] for p in PREGUNTAS}
        resultado = aplicacion.recomendar_deportes(respuestas)
        self.assertGreater(len(resultado), 0)
        self.assertLessEqual(len(resultado), aplicacion.MAX_RESULTADOS)
        slugs = [d["slug"] for d in DEPORTES]
        for deporte in resultado:
            self.assertIn(deporte["slug"], slugs)

    def test_encuesta_completa_muestra_resultados(self):
        datos = {p["clave"]: p["opciones"][0]["valor"] for p in PREGUNTAS}
        datos["csrf_token"] = self.token("/tu-deporte")
        html = self.cliente.post("/tu-deporte", data=datos).get_data(as_text=True)
        self.assertIn('class="resultado"', html)

    def test_encuesta_incompleta_muestra_error(self):
        datos = {"csrf_token": self.token("/tu-deporte"), PREGUNTAS[0]["clave"]: PREGUNTAS[0]["opciones"][0]["valor"]}
        html = self.cliente.post("/tu-deporte", data=datos).get_data(as_text=True)
        self.assertIn("Responde las", html)


# ==========================================
# 3. Inscripción
# ==========================================

class PruebasInscripcion(PruebaBase):

    def setUp(self):
        super().setUp()
        self.registrar()   # para inscribirse hay que tener cuenta

    def datos_validos(self):
        return {"csrf_token": self.token("/inscripcion"), "nombre": "Ana López", "edad": "20",
                "telefono": "5512345678", "correo": "", "disciplina": "natacion",
                "horario": "Sábados", "tutor": ""}

    def test_inscripcion_valida_se_guarda(self):
        respuesta = self.cliente.post("/inscripcion", data=self.datos_validos())
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/inscripcion/lista", respuesta.location)
        self.assertEqual(len(database.obtener_inscripciones()), 1)

    def test_la_inscripcion_sale_en_mis_inscripciones(self):
        self.cliente.post("/inscripcion", data=self.datos_validos())
        html = self.html("/mis-inscripciones")
        self.assertIn("Natación", html)

    def test_el_formulario_ya_trae_nombre_y_correo(self):
        html = self.html("/inscripcion")
        self.assertIn('value="Ana López"', html)
        self.assertIn('value="ana@correo.com"', html)

    def test_campos_vacios_no_se_guardan(self):
        datos = self.datos_validos()
        datos["nombre"] = ""
        datos["telefono"] = ""
        html = self.cliente.post("/inscripcion", data=datos).get_data(as_text=True)
        self.assertIn("Escribe tu nombre completo.", html)
        self.assertEqual(len(database.obtener_inscripciones()), 0)

    def test_telefono_y_edad_invalidos(self):
        datos = self.datos_validos()
        datos["telefono"] = "123"
        datos["edad"] = "abc"
        html = self.cliente.post("/inscripcion", data=datos).get_data(as_text=True)
        self.assertIn("El teléfono debe tener 10 dígitos", html)
        self.assertIn("La edad debe ser un número.", html)
        self.assertEqual(len(database.obtener_inscripciones()), 0)

    def test_menor_de_edad_necesita_tutor(self):
        datos = self.datos_validos()
        datos["edad"] = "12"
        html = self.cliente.post("/inscripcion", data=datos).get_data(as_text=True)
        self.assertIn("escribe el nombre de tu padre, madre o tutor", html)


# ==========================================
# 4. Cuentas: registro e inicio de sesión
# ==========================================

class PruebasCuentas(PruebaBase):

    def test_sin_cuenta_la_inscripcion_manda_al_login(self):
        respuesta = self.cliente.get("/inscripcion?deporte=box")
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/login", respuesta.location)
        self.assertIn("siguiente=inscripcion", respuesta.location)

    def test_registro_crea_la_cuenta_y_entra(self):
        respuesta = self.registrar()
        self.assertEqual(respuesta.status_code, 302)
        self.assertIsNotNone(database.buscar_usuario("ana@correo.com"))
        self.assertIn("Mis inscripciones", self.html("/"))

    def test_la_contrasena_se_guarda_cifrada(self):
        self.registrar()
        usuario = database.buscar_usuario("ana@correo.com")
        self.assertNotEqual(usuario["password_hash"], "contrasena123")

    def test_correo_repetido_no_se_registra(self):
        self.registrar()
        self.cliente.get("/logout")
        html = self.registrar().get_data(as_text=True)
        self.assertIn("Ya hay una cuenta con ese correo.", html)

    def test_contrasena_corta_no_se_registra(self):
        html = self.registrar(password="corta").get_data(as_text=True)
        self.assertIn("al menos 8 caracteres", html)
        self.assertIsNone(database.buscar_usuario("ana@correo.com"))

    def test_iniciar_sesion_con_correo(self):
        self.registrar()
        self.cliente.get("/logout")
        respuesta = self.cliente.post("/login", data={
            "csrf_token": self.token("/login"), "correo": "ANA@correo.com", "password": "contrasena123",
        })
        self.assertEqual(respuesta.status_code, 302)
        self.assertEqual(self.cliente.get("/mis-inscripciones").status_code, 200)

    def test_despues_de_entrar_regresa_a_la_inscripcion(self):
        respuesta = self.registrar(url="/registro?siguiente=inscripcion&deporte=box")
        self.assertIn("/inscripcion?deporte=box", respuesta.location)

    def test_no_regresa_a_paginas_de_fuera(self):
        respuesta = self.registrar(url="/registro?siguiente=https://otra-pagina.com")
        self.assertTrue(respuesta.location.endswith("/"))

    def test_el_admin_ve_sus_opciones_en_el_menu(self):
        self.assertNotIn("Inscritos", self.html("/"))
        self.iniciar_sesion()
        html = self.html("/")
        self.assertIn("Anuncios", html)
        self.assertIn("Inscritos", html)


# ==========================================
# 5. Seguridad: CSRF y acceso del administrador
# ==========================================

class PruebasSeguridad(PruebaBase):

    def test_formulario_sin_codigo_csrf_se_rechaza(self):
        respuesta = self.cliente.post("/login", data={"correo": "coach", "password": "tepalcates2026"})
        self.assertEqual(respuesta.status_code, 400)
        self.assertIn("Formulario no válido", respuesta.get_data(as_text=True))

    def test_contrasena_incorrecta(self):
        html = self.cliente.post("/login", data={
            "csrf_token": self.token("/login"), "correo": "coach", "password": "otra",
        }).get_data(as_text=True)
        self.assertIn("Correo o contraseña incorrectos.", html)

    def test_una_cuenta_normal_no_entra_al_panel(self):
        self.registrar()
        self.assertIn("/login", self.cliente.get("/admin").location)

    def test_sin_sesion_el_panel_manda_al_login(self):
        for url in ["/admin", "/admin/anuncios/1/editar"]:
            with self.subTest(url=url):
                respuesta = self.cliente.get(url)
                self.assertEqual(respuesta.status_code, 302)
                self.assertIn("/login", respuesta.location)

    def test_sin_sesion_no_se_puede_crear_anuncio(self):
        datos = dict(ANUNCIO_VALIDO, csrf_token=self.token("/login"))
        respuesta = self.cliente.post("/admin/anuncios/crear", data=datos)
        self.assertIn("/login", respuesta.location)
        self.assertEqual(database.contar_anuncios(), 0)

    def test_la_sesion_continua_entre_paginas(self):
        self.iniciar_sesion()
        self.assertEqual(self.cliente.get("/admin").status_code, 200)
        self.assertEqual(self.cliente.get("/admin").status_code, 200)

    def test_cerrar_sesion(self):
        self.iniciar_sesion()
        self.cliente.get("/logout")
        self.assertIn("/login", self.cliente.get("/admin").location)


# ==========================================
# 6. Anuncios: CRUD (crear, leer, editar y eliminar)
# ==========================================

class PruebasAnuncios(PruebaBase):

    def setUp(self):
        super().setUp()
        self.iniciar_sesion()
        self.codigo = self.token("/admin")

    def crear(self, **cambios):
        datos = dict(ANUNCIO_VALIDO, csrf_token=self.codigo)
        datos.update(cambios)
        return self.cliente.post("/admin/anuncios/crear", data=datos)

    def test_crear_anuncio(self):
        respuesta = self.crear()
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/avisos/", respuesta.location)
        self.assertEqual(database.contar_anuncios(), 1)

    def test_leer_anuncio_con_fecha_en_espanol(self):
        self.crear()
        html = self.html("/avisos")
        self.assertIn(ANUNCIO_VALIDO["titulo"], html)
        self.assertIn("18 de septiembre de 2026", html)

    def test_editar_anuncio(self):
        self.crear()
        id_anuncio = database.obtener_anuncios()[0]["id"]
        datos = dict(ANUNCIO_VALIDO, csrf_token=self.codigo, titulo="Horario nuevo de fútbol")
        self.cliente.post("/admin/anuncios/%d/editar" % id_anuncio, data=datos)
        self.assertEqual(database.buscar_anuncio(id_anuncio)["titulo"], "Horario nuevo de fútbol")

    def test_eliminar_anuncio(self):
        self.crear()
        id_anuncio = database.obtener_anuncios()[0]["id"]
        self.cliente.post("/admin/anuncios/%d/eliminar" % id_anuncio, data={"csrf_token": self.codigo})
        self.assertEqual(database.contar_anuncios(), 0)

    def test_eliminar_por_get_no_esta_permitido(self):
        self.crear()
        id_anuncio = database.obtener_anuncios()[0]["id"]
        self.assertEqual(self.cliente.get("/admin/anuncios/%d/eliminar" % id_anuncio).status_code, 405)
        self.assertEqual(database.contar_anuncios(), 1)

    def test_datos_invalidos_no_se_guardan(self):
        casos = [
            ({"titulo": "Ho"}, "El título debe tener entre 3 y 80 caracteres."),
            ({"mensaje": "corto"}, "El mensaje debe tener entre 10 y 400 caracteres."),
            ({"tipo": "Fiesta"}, "Elige uno de los tipos de la lista."),
            ({"fecha": "2026-02-30"}, "Escribe una fecha válida."),
        ]
        for cambio, mensaje in casos:
            with self.subTest(cambio=cambio):
                respuesta = self.crear(**cambio)
                self.assertEqual(respuesta.status_code, 400)
                self.assertIn(mensaje, respuesta.get_data(as_text=True))
        self.assertEqual(database.contar_anuncios(), 0)

    def test_codigo_en_el_titulo_se_muestra_como_texto(self):
        self.crear(titulo="<script>alert(1)</script>")
        html = self.html("/avisos")
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)
        self.assertNotIn("<script>alert(1)", html)

    def test_anuncio_que_no_existe_da_404(self):
        self.assertEqual(self.cliente.get("/admin/anuncios/999/editar").status_code, 404)
        self.assertEqual(self.cliente.get("/avisos/999").status_code, 404)

    def test_paginas_de_10_avisos(self):
        for numero in range(1, 13):
            database.guardar_anuncio("Aviso %d" % numero, "Mensaje de prueba %d." % numero,
                                     "Aviso", "2026-10-%02d" % numero)
        self.assertEqual(self.html("/avisos").count('class="card aviso"'), 10)
        self.assertEqual(self.html("/avisos?pagina=2").count('class="card aviso"'), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)


# ==========================================
# 7. Deportes en la base de datos (panel del admin)
# ==========================================

# Una foto PNG mínima (1 x 1 píxel), para probar que se pueda subir
PNG_CHIQUITO = (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
                b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\x0f"
                b"\x00\x00\x01\x01\x00\x05\x18\xd8N\x00\x00\x00\x00IEND\xaeB`\x82")


class PruebasDeportes(PruebaBase):

    def setUp(self):
        super().setUp()
        self.iniciar_sesion()

    def datos_deporte(self, **cambios):
        datos = {
            "csrf_token": self.token("/admin/deportes/nuevo"),
            "nombre": "Ajedrez Rápido",
            "categoria": "Individual",
            "descripcion": "Juego de estrategia para entrenar la mente.",
            "descripcion_larga": "Partidas rápidas que entrenan la concentración y la paciencia.",
            "beneficios": "Mejora tu concentración.\nAprendes a planear.",
            "horario": "", "edades": "", "que_llevar": "", "reglas": "", "credito_foto": "",
        }
        datos.update(cambios)
        return datos

    def test_los_11_deportes_estan_en_la_base(self):
        self.assertEqual(len(database.obtener_deportes()), len(DEPORTES))

    def test_agregar_deporte(self):
        respuesta = self.cliente.post("/admin/deportes/nuevo", data=self.datos_deporte())
        self.assertEqual(respuesta.status_code, 302)
        deporte = database.buscar_deporte("ajedrez-rapido")
        self.assertEqual(deporte["nombre"], "Ajedrez Rápido")
        self.assertEqual(deporte["beneficios"], ["Mejora tu concentración.", "Aprendes a planear."])
        # Lo que se dejó vacío dice [POR CONFIRMAR]
        self.assertEqual(deporte["horario"], "[POR CONFIRMAR]")
        self.assertIn("Ajedrez Rápido", self.html("/deportes"))

    def test_nombre_repetido_no_se_agrega(self):
        respuesta = self.cliente.post("/admin/deportes/nuevo", data=self.datos_deporte(nombre="Natación"))
        self.assertEqual(respuesta.status_code, 400)
        self.assertEqual(len(database.obtener_deportes()), len(DEPORTES))

    def test_editar_deporte_conserva_los_iconos(self):
        datos = self.datos_deporte(nombre="Natación", categoria="Individual",
                                   que_llevar="Traje de baño\nCandado")
        datos["csrf_token"] = self.token("/admin/deportes/natacion/editar")
        respuesta = self.cliente.post("/admin/deportes/natacion/editar", data=datos)
        self.assertEqual(respuesta.status_code, 302)
        deporte = database.buscar_deporte("natacion")
        self.assertEqual(deporte["descripcion"], "Juego de estrategia para entrenar la mente.")
        # "Traje de baño" ya existía: conserva su icono; "Candado" es nuevo: lleva la palomita
        self.assertEqual(deporte["que_llevar"], [
            {"nombre": "Traje de baño", "icono": "traje.svg"},
            {"nombre": "Candado", "icono": "palomita.svg"},
        ])

    def test_eliminar_deporte(self):
        respuesta = self.cliente.post("/admin/deportes/box/eliminar",
                                      data={"csrf_token": self.token("/admin")})
        self.assertEqual(respuesta.status_code, 302)
        self.assertIsNone(database.buscar_deporte("box"))
        self.assertEqual(self.cliente.get("/deportes/box").status_code, 404)
        # El test "Tu deporte" sigue funcionando sin ese deporte
        self.assertEqual(self.cliente.get("/tu-deporte").status_code, 200)

    def test_subir_foto(self):
        # Guardamos la foto en una carpeta temporal para no tocar static/img
        carpeta_static = app.static_folder
        app.static_folder = tempfile.mkdtemp(prefix="ollinkan_static_", dir=CARPETA_TEMPORAL)
        os.makedirs(os.path.join(app.static_folder, "img", "deportes"))
        try:
            datos = self.datos_deporte()
            datos["foto"] = (io.BytesIO(PNG_CHIQUITO), "mi foto.png")
            respuesta = self.cliente.post("/admin/deportes/nuevo", data=datos,
                                          content_type="multipart/form-data")
            self.assertEqual(respuesta.status_code, 302)
            self.assertEqual(database.buscar_deporte("ajedrez-rapido")["imagen"], "deportes/ajedrez-rapido.png")
            self.assertTrue(os.path.exists(os.path.join(app.static_folder, "img", "deportes", "ajedrez-rapido.png")))
        finally:
            app.static_folder = carpeta_static

    def test_un_archivo_que_no_es_foto_se_rechaza(self):
        datos = self.datos_deporte()
        datos["foto"] = (io.BytesIO(b"esto no es una foto"), "virus.jpg")
        respuesta = self.cliente.post("/admin/deportes/nuevo", data=datos,
                                      content_type="multipart/form-data")
        self.assertEqual(respuesta.status_code, 400)
        self.assertIsNone(database.buscar_deporte("ajedrez-rapido"))

    def test_una_cuenta_normal_no_puede_agregar_deportes(self):
        self.cliente.get("/logout")
        self.registrar()
        respuesta = self.cliente.get("/admin/deportes/nuevo")
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/login", respuesta.headers["Location"])


# ==========================================
# 8. Eventos del Inicio
# ==========================================

class PruebasEventos(PruebaBase):

    def test_el_admin_crea_un_evento_y_sale_en_el_inicio(self):
        self.iniciar_sesion()
        respuesta = self.cliente.post("/admin/eventos/crear", data={
            "csrf_token": self.token("/admin"),
            "nombre": "Torneo de voleibol", "fecha": "2099-11-08", "hora": "10:00",
        })
        self.assertEqual(respuesta.status_code, 302)
        html = self.html("/")
        self.assertIn("Torneo de voleibol", html)
        self.assertIn("10:00 h", html)

    def test_los_eventos_pasados_no_salen(self):
        database.guardar_evento("Evento viejo", "2000-01-01", "09:00")
        self.assertNotIn("Evento viejo", self.html("/"))

    def test_evento_con_fecha_mala_no_se_guarda(self):
        self.iniciar_sesion()
        self.cliente.post("/admin/eventos/crear", data={
            "csrf_token": self.token("/admin"),
            "nombre": "Torneo", "fecha": "2099-02-30", "hora": "10:00",
        })
        self.assertEqual(database.obtener_eventos(), [])


# ==========================================
# 9. Maestros: el admin da el permiso; el maestro solo hace lo esencial
# ==========================================

class PruebasMaestros(PruebaBase):

    def setUp(self):
        super().setUp()
        # Ana crea su cuenta y el admin la hace maestra de Karate
        self.registrar()
        self.id_ana = database.buscar_usuario("ana@correo.com")["id"]
        self.cliente.get("/logout")
        self.iniciar_sesion()
        self.cliente.post("/admin/usuarios/%d/rol" % self.id_ana, data={
            "csrf_token": self.token("/admin"), "rol": "maestro", "deporte": "karate",
        })
        self.cliente.get("/logout")
        # Ana entra con su correo
        self.cliente.post("/login", data={
            "csrf_token": self.token("/login"),
            "correo": "ana@correo.com", "password": "contrasena123",
        })

    def test_el_maestro_ve_su_panel(self):
        self.assertIn("Mi panel", self.html("/"))
        self.assertEqual(self.cliente.get("/maestro").status_code, 200)

    def test_el_maestro_cambia_el_horario_de_su_deporte(self):
        self.cliente.post("/maestro/horario", data={
            "csrf_token": self.token("/maestro"),
            "horario": "Martes y jueves de 17:00 a 19:00",
            "slug": "natacion",       # aunque lo intente, solo cambia SU deporte
        })
        self.assertEqual(database.buscar_deporte("karate")["horario"], "Martes y jueves de 17:00 a 19:00")
        self.assertEqual(database.buscar_deporte("natacion")["horario"], "[POR CONFIRMAR]")

    def test_el_maestro_publica_un_aviso(self):
        datos = dict(ANUNCIO_VALIDO)
        datos["csrf_token"] = self.token("/maestro")
        respuesta = self.cliente.post("/maestro/avisos/crear", data=datos)
        self.assertEqual(respuesta.status_code, 302)
        self.assertEqual(len(database.anuncios_de_autor(self.id_ana)), 1)

    def test_el_maestro_crea_un_evento(self):
        self.cliente.post("/maestro/eventos/crear", data={
            "csrf_token": self.token("/maestro"),
            "nombre": "Exhibición de karate", "fecha": "2099-11-15", "hora": "12:00",
        })
        self.assertEqual(len(database.obtener_eventos(self.id_ana)), 1)

    def test_el_maestro_no_borra_avisos_de_otros(self):
        id_admin = database.guardar_anuncio("Aviso del admin", "Este aviso lo publicó el admin.", "Aviso", "2026-09-18")
        respuesta = self.cliente.post("/maestro/avisos/%d/eliminar" % id_admin,
                                      data={"csrf_token": self.token("/maestro")})
        self.assertEqual(respuesta.status_code, 404)
        self.assertIsNotNone(database.buscar_anuncio(id_admin))

    def test_el_maestro_no_entra_al_panel_del_admin(self):
        self.assertEqual(self.cliente.get("/admin").status_code, 302)
        self.assertEqual(self.cliente.get("/admin/deportes/karate/editar").status_code, 302)

    def test_si_le_quitan_el_permiso_ya_no_entra(self):
        database.cambiar_rol(self.id_ana, "usuario", None)
        self.assertEqual(self.cliente.get("/maestro").status_code, 302)

    def test_una_cuenta_normal_no_entra_al_panel_del_maestro(self):
        self.cliente.get("/logout")
        self.registrar(correo="beto@correo.com")
        self.assertEqual(self.cliente.get("/maestro").status_code, 302)


# ==========================================
# 10. El número de deportes sigue a la base de datos
# ==========================================

class PruebasTotalDeportes(PruebaBase):

    def test_contar_deportes(self):
        self.assertEqual(database.contar_deportes(), len(DEPORTES))

    def test_el_numero_cambia_al_borrar_un_deporte(self):
        database.eliminar_deporte("box")
        total = len(DEPORTES) - 1
        self.assertIn("Las %d disciplinas" % total, self.html("/deportes"))
        self.assertIn("%d deportes" % total, self.html("/tepalcates"))
        self.assertIn("%d <span" % total, self.html("/"))
