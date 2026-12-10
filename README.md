# Ollinkan

Página web del Deportivo Tepalcates (Chimalhuacán, Estado de México) que promueve
sus 11 actividades deportivas como prevención de adicciones.
Hecha con Python, Flask (más Flask-WTF para la seguridad de los formularios),
HTML, CSS y un poco de JavaScript.

## Requisitos

- Python 3 instalado (al instalarlo, marcar la casilla **"Add Python to PATH"**).

## Cómo ejecutarlo en Windows

Abre una terminal (PowerShell o Símbolo del sistema) dentro de la carpeta del proyecto.

1. Crear un entorno virtual (solo la primera vez):

   ```
   python -m venv venv
   ```

2. Activar el entorno virtual:

   - En PowerShell:
     ```
     venv\Scripts\Activate.ps1
     ```
     Si sale un error de "ejecución de scripts deshabilitada", ejecuta primero
     `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentarlo.
   - En Símbolo del sistema (cmd):
     ```
     venv\Scripts\activate.bat
     ```

3. Instalar Flask y Flask-WTF (la primera vez, y cada vez que cambie `requirements.txt`):

   ```
   pip install -r requirements.txt
   ```

4. Ejecutar la página:

   ```
   python app.py
   ```

5. Abrir en el navegador: <http://127.0.0.1:5000>

Para detener el servidor, presiona `Ctrl + C` en la terminal.
Ten abierto un solo servidor a la vez; si cierras la ventana sin `Ctrl + C`,
puede quedarse funcionando con el código viejo.

La base de datos (`instance/ollinkan.db`) se crea sola la primera vez que
se ejecuta la app. Para empezar de cero, detén el servidor y borra ese archivo.

## Programa Ollinkan.exe

Para abrir la página sin Python ni VS Code se entrega `dist/Ollinkan.zip`: se
descomprime, se abre la carpeta `Ollinkan` y se da doble clic a `Ollinkan.exe`.
Se abre una ventana negra (el servidor) y el navegador abre la página. Para
apagarla se cierra esa ventana. Los datos se guardan en `instance/`, junto al `.exe`.

Para volver a crear el `.exe` después de cambiar el código, se necesita
PyInstaller (solo para crearlo; no es parte de la página ni de `requirements.txt`):

```
venv\Scripts\python.exe -m pip install pyinstaller
crear_exe.bat
```

## Pruebas

En la carpeta `tests/` hay 62 pruebas automáticas (con `unittest`, que ya viene
con Python). Usan una base de datos temporal, así que no cambian los datos reales.
Para correrlas, desde la carpeta del proyecto:

```
python -m unittest -v
```

## Acceso de administrador

Entra en <http://127.0.0.1:5000/login>, el mismo inicio de sesión de todos (también está en el menú y en el pie). Ya dentro, el menú muestra "Panel", "Anuncios" e "Inscritos". Desde el panel el admin publica anuncios, agrega, edita y borra deportes (con su foto), crea eventos, hace maestro a una cuenta y ve las inscripciones.

Un **maestro** es una cuenta normal a la que el admin le dio ese permiso (sección "Maestros" del panel). Entra con su correo y en el menú le sale "Mi panel": ahí solo puede cambiar el horario de su deporte, publicar avisos y crear eventos.

- Usuario: `coach`
- Contraseña de desarrollo: `tepalcates2026`

Ese usuario se crea solo la primera vez, si todavía no hay administradores.
Para usar otros datos, antes de crear la base (o después de borrar
`instance/ollinkan.db`), define estas variables en PowerShell y luego ejecuta la app:

```
$env:ADMIN_USUARIO = "coach"
$env:ADMIN_PASSWORD = "otra-contraseña"
$env:SECRET_KEY = "una-frase-larga-y-secreta"
python app.py
```

## Rutas de la página

| Dirección | Qué es |
|---|---|
| `/` | Inicio (muestra los 3 avisos más recientes y los próximos eventos) |
| `/deportes` | Las disciplinas (`?tipo=combate`, `equipo` o `individual`) |
| `/deportes/<deporte>` y `/deportes/<deporte>/requisitos` | Detalle y requisitos de un deporte |
| `/tu-deporte` | Test "Encuentra tu deporte" |
| `/salud` | Beneficios del ejercicio para la salud (tarjeta "Mejora tu salud") |
| `/prevencion` | Infografía: cómo el deporte previene adicciones (tarjeta "Previene adicciones") |
| `/tepalcates` | Dirección y fotos del deportivo (tarjeta "Conoce el Tepalcates") |
| `/inscripcion` | Formulario de inscripción (pide tener cuenta) |
| `/registro` | Crear cuenta (nombre, correo y contraseña) |
| `/login` y `/logout` | Entrar y salir (gente con cuenta y administrador) |
| `/mis-inscripciones` | Inscripciones de la cuenta que inició sesión |
| `/avisos` | Avisos del coach (`?tipo=Aviso` para filtrar, `?pagina=2` para la siguiente página) |
| `/avisos/<id>` | Un solo aviso |
| `/admin` | Panel: anuncios, deportes, eventos, maestros e inscripciones |
| `/admin/deportes/nuevo` y `/admin/deportes/<deporte>/editar` | Agregar o editar un deporte (con foto) |
| `/admin/deportes/<deporte>/eliminar` | Eliminar un deporte (solo POST) |
| `/admin/eventos/crear` y `/admin/eventos/<id>/eliminar` | Crear o eliminar un evento (solo POST) |
| `/admin/usuarios/<id>/rol` | Hacer maestro a una cuenta, o quitarle el permiso (solo POST) |
| `/maestro` | Panel del maestro: horario de su deporte, sus avisos y sus eventos |
| `/admin/anuncios/crear` | Publicar un anuncio (solo POST) |
| `/admin/anuncios/<id>/editar` | Editar un anuncio (GET muestra el formulario, POST guarda) |
| `/admin/anuncios/<id>/eliminar` | Eliminar un anuncio (solo POST) |

Las rutas de `/admin` piden haber iniciado sesión como admin, y las de `/maestro` como maestro. Todos los formularios que
se envían con POST llevan un código CSRF escondido; sin él se rechazan.

## Estructura

```
olllinkan/
├── app.py              # Aplicación Flask y rutas
├── database.py         # Base de datos (sqlite3): inscripciones, cuentas, anuncios, deportes y eventos
├── datos.py            # Los 11 deportes iniciales y las preguntas del test
├── contenido.py        # Textos, datos, fuentes y fotos de las tarjetas del Inicio
├── requirements.txt    # Librerías necesarias (Flask y Flask-WTF)
├── tests/              # Pruebas automáticas (python -m unittest -v)
├── reportes/           # Manual técnico y reportes en Word
├── templates/          # Páginas HTML
│   ├── base.html       # Plantilla común
│   ├── index.html      # Página de inicio
│   └── avisos.html     # Avisos (y aviso_detalle.html, uno solo)
├── static/
│   ├── css/            # Hojas de estilo
│   ├── js/             # anuncios.js (formulario de anuncios y filtro de avisos)
│   └── img/            # Imágenes e iconos
└── bocetos/            # Diseños de cada página
```
