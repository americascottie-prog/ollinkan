# Ollinkan — reglas del proyecto

Proyecto escolar: página web con Flask que promueve las 11 actividades deportivas
del Deportivo Tepalcates (Chimalhuacán, Estado de México) como prevención de adicciones.

## Reglas (aplican a todo el proyecto)

1. **Fidelidad a los bocetos.** Cada página debe parecerse lo más posible a su
   imagen en `bocetos/`. Antes de crear o modificar una página, revisar su boceto
   (colores, tipografía, orden de las secciones, tamaños y espacios). El boceto SÍ
   se puede cambiar, siempre y cuando el usuario lo pida de forma explícita; sin
   esa petición, se respeta tal cual.
2. **Comentarios en español y código sencillo**, de nivel escolar, porque el
   proyecto se explica en clase. Preferir código claro aunque sea un poco más largo
   antes que trucos avanzados.
3. **Solo Flask, CSS y JavaScript.** Se permite únicamente Flask, HTML, CSS y
   JavaScript puro. `requirements.txt` solo contiene Flask y Flask-WTF. Nada de
   frameworks CSS (Bootstrap, Tailwind), librerías de JavaScript (jQuery, GSAP,
   etc.) ni scripts externos. Excepciones ya aprobadas (no hay que volver a pedir
   permiso): las tipografías de Google Fonts (Barlow y Barlow Condensed), que se
   cargan en `templates/base.html`, y **Flask-WTF** para la protección CSRF. Si
   para algo especial hiciera falta otra librería, NO la agregues: detente,
   explícame qué necesitas y por qué, y espera mi respuesta.

## Estilo visual

- Colores y clases reutilizables (`.btn`, `.card`, `.muted`, `.disp`) en
  `static/css/estilos.css`; usar sus variables (`var(--cian)`, etc.) en lugar
  de escribir los colores de nuevo.
- Títulos: Barlow Condensed 800 itálica en mayúsculas (clase `.disp`).
- En celular la barra y el pie se acomodan con `flex-wrap`, sin menú hamburguesa.
- Cada página envuelve su contenido en `<div class="contenedor">` (ancho máximo
  y márgenes). Así una franja puede ir de lado a lado fuera del contenedor.
- `.relleno` es el recuadro rayado de los bocetos: se usa cuando falta una foto.
  Las plantillas preguntan `{% if existe_imagen('banner.jpg') %}` (función de
  `app.py`) y, si la foto no existe, muestran `.relleno`.
- Fotos pendientes: `static/img/banner.jpg`, una por deporte en
  `static/img/deportes/<slug>.jpg` (por ejemplo `natacion.jpg`, `lima-lama.jpg`),
  las de los equipos en `static/img/comunidad/` y las del deportivo en
  `static/img/tepalcates/` (nombres exactos en `contenido.py`).
- `.etiqueta` con `.horario`, `.suspension`, `.nueva` o `.aviso` da el color de cada
  tipo de aviso (`TIPOS_ANUNCIO` en `app.py` dice qué clase e icono lleva cada tipo).
- Los iconos son archivos SVG en `static/img/iconos/` (blancos; los de "Qué llevar"
  y los de los tipos de aviso llevan su color).

## Páginas y su boceto

| Boceto | Página | Notas del diseño |
|---|---|---|
| 1 · Inicio | `/` | Pie con el lema "Juntos por una comunidad más fuerte" en cian. |
| 2 · Deportes | `/deportes` | Las 11 disciplinas, filtros: Todos, Artes marciales y combate, En equipo, Individuales. |
| 3 · Detalle de deporte | detalle de cada deporte | Menú marca "Deportes". Migas: Deportes / Natación. |
| 4 · Inscripción | `/inscripcion` | Menú: el botón "Inscríbete" lleva un aro blanco como página actual. |
| 5 · Avisos | `/avisos` | Anuncios reales de la tabla `anuncios`, del más reciente al más antiguo. Pedido del usuario: filtro por tipo (`?tipo=`) y páginas de 10 (`?pagina=`). Cada aviso tiene su página `/avisos/<id>`; al publicar uno, el coach llega ahí con la animación "¡Anuncio publicado!". |
| 6 · Encuentra tu deporte | `/tu-deporte` | Mínimo 10 preguntas con opciones; el resultado se calcula en Flask y se muestra en un máximo de 4 tarjetas animadas (pedido del usuario; difiere del boceto a propósito). |
| 7 · Requisitos de Natación | requisitos de un deporte | Menú marca "Deportes". |
| 8 · Acceso administrador | `/login` y `/registro` | Pedido del usuario: un solo login para todos (la gente con su correo, el admin con su usuario) y "Crear cuenta" con el mismo diseño. Sin barra superior ni pie. |
| 9 · Panel de administrador | panel del admin | Pedido del usuario: usa la barra y el pie del sitio (ya no tiene barra ni menú lateral propios); en el menú, el admin ve "Anuncios", "Inscritos" y "Cerrar sesión". Sección `#anuncios`: "Crear anuncio" a la izquierda y "Anuncios publicados" (Editar/Eliminar) a la derecha. |
| (sin boceto) · Tarjetas del Inicio | `/salud`, `/salud-mental`, `/prevencion` (plantilla `info.html`); `/comunidad`, `/tepalcates` (plantilla `galeria.html`) | Pedido del usuario. Cada una usa el color de su tarjeta. Texto, datos y fuentes en `contenido.py`: solo datos de estudios y encuestas reales, cada uno con su número de fuente. Las fotos que faltan se ven como `.relleno` con el nombre exacto del archivo. |

- Ya no hay página de bienvenida (se quitó a pedido del usuario): `/` abre el Inicio directo.
- Sin animación de entrada en el detalle de un deporte (se quitó a pedido del usuario).

En los bocetos 2 a 7 el centro del pie dice "Abierto de lunes a viernes y
sábados" en texto normal; solo el Inicio muestra el lema. `base.html` ya hace
este cambio según `request.endpoint`.

- La portada se construye en `templates/index.html` (no crear `inicio.html`).
- Las rutas del detalle y de los requisitos deben llamarse (nombre de la
  función) `detalle_deporte` y `requisitos_deporte`: `base.html` ya marca
  "Deportes" en el menú con esos nombres.
- Para quitar la barra o el pie (login y panel del admin), la página deja
  vacíos los bloques `{% block barra %}{% endblock %}` y
  `{% block pie %}{% endblock %}`.
- **CSRF (Flask-WTF):** todo formulario con `method="post"` lleva
  `<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">`;
  sin él, Flask-WTF lo rechaza y se muestra `templates/csrf.html`.
- JavaScript: cada página lo carga en `{% block scripts %}` de `base.html`
  (solo donde se usa). Excepción: `static/js/idiomas.js` lo carga `base.html`
  en todas las páginas. Siempre `textContent`, nunca `innerHTML`, y la página
  debe funcionar sin JavaScript. Nunca usar `|safe` con datos de la gente.

Las 11 disciplinas: Wushu, Taekwondo, Karate, Lima Lama, Box (combate);
Natación, Atletismo (individual); Básquetbol, Fútbol, Voleibol, Tocho bandera
(en equipo).

## Estructura

- `app.py` — aplicación Flask y rutas.
- `contenido.py` — páginas de las tarjetas del Inicio (`PAGINA_SALUD`, `PAGINA_MENTE`,
  `PAGINA_PREVENCION`, `PAGINA_COMUNIDAD`, `PAGINA_TEPALCATES`), sus fuentes y las
  listas de fotos pendientes (`FOTOS_COMUNIDAD`, `FOTOS_TEPALCATES`).
- `database.py` — base de datos con `sqlite3` (sin SQLAlchemy). El archivo
  `instance/ollinkan.db` se crea solo al iniciar la app. Siempre usar consultas
  con parámetros (`?`), nunca pegar textos dentro del SQL.
- Administrador: tabla `administradores` con la contraseña cifrada
  (`generate_password_hash`). Las rutas del panel llevan `@login_requerido`
  (en `app.py`), que revisa `session["admin"]`. `SECRET_KEY`, `ADMIN_USUARIO`
  y `ADMIN_PASSWORD` vienen de variables de entorno con valores de desarrollo.
- Cuentas (pedido del usuario): tabla `usuarios` (nombre, correo único, contraseña
  cifrada). Para inscribirse hay que tener cuenta (`@cuenta_requerida`, revisa
  `session["usuario_id"]`); la inscripción guarda `id_usuario` y sale en
  `/mis-inscripciones`. `/login` sirve para todos: primero busca al admin por usuario y
  luego la cuenta por correo. Después de entrar regresa solo a las páginas de
  `PAGINAS_DESPUES_DE_ENTRAR`. El menú de `base.html` cambia según la sesión.
- Panel `/admin`: secciones `#anuncios` y `#inscritos` en una sola página.
- Anuncios: tabla `anuncios` (id, titulo 3-80, mensaje 10-400, tipo, fecha
  "AAAA-MM-DD", creado_en automático). Solo 4 tipos: "Cambio de horario",
  "Suspensión de clases", "Nueva actividad" y "Aviso" (`TIPOS_ANUNCIO`).
  `validar_anuncio()` en `app.py` revisa todo en el servidor. Crear, editar y
  eliminar son POST en `/admin/anuncios/...` con `@login_requerido`; después
  redirigen (POST-redirect-GET) con un `flash`. El filtro `|fecha_es` escribe
  la fecha en español ("18 de septiembre de 2026").
- `static/js/anuncios.js` — contador, vista previa, revisión de campos y ventana
  de eliminar (panel); filtro sin recargar (Avisos).
- `static/js/idiomas.js` — botón de idioma ES / EN del menú principal. Hecho
  solo con JavaScript (la maestra pidió JavaScript, no Flask). Objeto `textos`
  (cada clave es igual al `data-texto` de un elemento y su texto en español
  debe ser idéntico al del HTML), `cambiarIdioma(idioma)` (cambia todo
  `[data-texto]` y las fechas `[data-fecha]`, y le pone `lang` a cada texto
  traducido; `<html lang>` se queda en "es" porque casi todo sigue en español) y el idioma
  guardado en `localStorage` (si no hay uno válido, español). Traduce el menú,
  el pie y el Inicio (`index.html`); las tarjetas y eventos del Inicio llevan
  una `"clave"` en `app.py`. No se traduce lo que escribe el coach ni los
  nombres (Ollinkan, Deportivo Tepalcates, deportes). Estilo: `.idioma` y
  `.idioma-opcion` en `estilos.css`.
- `datos.py` — los 11 deportes (`DEPORTES`), los filtros y `buscar_deporte(slug)`.
  Los datos desconocidos dicen "[POR CONFIRMAR]".
- `templates/` — páginas HTML (plantillas Jinja); `base.html` es la plantilla común.
- `static/css/` — hojas de estilo.
- `static/img/` — imágenes de la página.
  - `logo.png` — logo completo (flor, nombre y lema); para el logo grande del Inicio.
  - `logo-icono.png` — solo la flor, recortada de `logo.png`; para la barra (56 px).
- `bocetos/` — los 9 diseños que la página debe copiar.
- `tests/test_ollinkan.py` — pruebas con `unittest` (`python -m unittest -v`).
  Cada prueba usa una base temporal nueva; nunca la real. Si se agrega una
  función, agregar su prueba.
- `reportes/` — manual técnico y reportes en Word para la maestra.
