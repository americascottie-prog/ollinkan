# Datos de los 11 deportes del Deportivo Tepalcates.
# Los datos que todavía no sabemos dicen "[POR CONFIRMAR]".
#
# Qué guarda cada deporte:
#   slug        -> nombre corto para la dirección web (ej. /deportes/natacion)
#   categoria   -> "Combate", "En equipo" o "Individual"
#   imagen      -> archivo dentro de static/img (si no existe, se ve un recuadro rayado)
#   que_llevar  -> objetos para cada clase; cada uno con su nombre y su icono
#                  (los iconos están en static/img/iconos)
#   reglas      -> reglas del lugar donde se entrena

POR_CONFIRMAR = "[POR CONFIRMAR]"
POR_CONFIRMAR_COACH = "[POR CONFIRMAR CON EL COACH]"

DEPORTES = [
    {
        "slug": "wushu",
        "nombre": "Wushu",
        "categoria": "Combate",
        "descripcion": "Arte marcial chino: técnica, flexibilidad y control del cuerpo.",
        "descripcion_larga": "Arte marcial chino que combina técnica, flexibilidad y control del cuerpo. "
                             "Aprenderás posturas y movimientos que mejoran tu equilibrio y tu concentración.",
        "beneficios": [
            "Mejora tu flexibilidad y tu equilibrio.",
            "Te ayuda a concentrarte y controlar tus movimientos.",
            "Te enseña paciencia y constancia.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/wushu.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "taekwondo",
        "nombre": "Taekwondo",
        "categoria": "Combate",
        "descripcion": "Arte marcial coreano de patadas; disciplina, respeto y fuerza.",
        "descripcion_larga": "Arte marcial coreano famoso por sus patadas. Desarrolla fuerza, elasticidad "
                             "y reflejos, siempre con respeto hacia tus compañeros y tu entrenador.",
        "beneficios": [
            "Fortalece tus piernas y mejora tu elasticidad.",
            "Desarrolla reflejos rápidos.",
            "Te enseña disciplina y respeto.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/taekwondo.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "karate",
        "nombre": "Karate",
        "categoria": "Combate",
        "descripcion": "Arte marcial japonés: golpes, bloqueos y una mente fuerte.",
        "descripcion_larga": "Arte marcial japonés de golpes y bloqueos. Además de defensa personal, "
                             "enseña autocontrol, constancia y una mente fuerte.",
        "beneficios": [
            "Aprendes defensa personal.",
            "Mejora tu autocontrol y tu concentración.",
            "Te da confianza en ti mismo.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/karate.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "lima-lama",
        "nombre": "Lima Lama",
        "categoria": "Combate",
        "descripcion": "Arte marcial de defensa personal que une varias tradiciones.",
        "descripcion_larga": "Arte marcial de defensa personal que une técnicas de varias tradiciones. "
                             "Mejora tu condición física y te enseña a reaccionar con calma.",
        "beneficios": [
            "Aprendes técnicas de defensa personal.",
            "Mejora tu coordinación y tu condición física.",
            "Te enseña a mantener la calma.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/lima-lama.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "box",
        "nombre": "Box",
        "categoria": "Combate",
        "descripcion": "Condición física, reflejos y disciplina en cada golpe.",
        "descripcion_larga": "Entrenamiento de golpes, desplazamientos y defensa. Mejora tu condición "
                             "física, tus reflejos y tu disciplina en cada sesión.",
        "beneficios": [
            "Mejora mucho tu condición física.",
            "Desarrolla reflejos y velocidad.",
            "Te ayuda a liberar el estrés.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/box.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "natacion",
        "nombre": "Natación",
        "categoria": "Individual",
        "descripcion": "Ejercicio completo en el agua para todas las edades.",
        "descripcion_larga": "Ejercicio completo en el agua que fortalece corazón, pulmones y músculos. "
                             "Aprende a nadar o mejora tu técnica con un entrenador del deportivo.",
        "beneficios": [
            "Mejora tu condición física y tu respiración.",
            "Bajo impacto en articulaciones: apta para casi cualquier edad.",
            "Te enseña constancia y a ponerte metas.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Alberca del Deportivo Tepalcates",
        "imagen": "deportes/natacion.jpg",
        "que_llevar": [
            {"nombre": "Traje de baño", "icono": "traje.svg"},
            {"nombre": "Gorra de natación", "icono": "gorra.svg"},
            {"nombre": "Goggles", "icono": "goggles.svg"},
            {"nombre": "Sandalias", "icono": "sandalias.svg"},
            {"nombre": "Toalla", "icono": "toalla.svg"},
        ],
        "reglas": [
            "Báñate antes de entrar al agua.",
            "No entres a la alberca sin tu entrenador.",
        ],
    },
    {
        "slug": "atletismo",
        "nombre": "Atletismo",
        "categoria": "Individual",
        "descripcion": "Carreras, saltos y lanzamientos: más esfuerzo, más resultados.",
        "descripcion_larga": "Carreras, saltos y lanzamientos para todos los niveles. Cada entrenamiento "
                             "te ayuda a superar tus propias marcas.",
        "beneficios": [
            "Fortalece tu corazón y tus piernas.",
            "Mejora tu velocidad y tu resistencia.",
            "Te enseña a superar tus propias marcas.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/atletismo.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "basquetbol",
        "nombre": "Básquetbol",
        "categoria": "En equipo",
        "descripcion": "Trabajo en equipo, enfoque y superación en la cancha.",
        "descripcion_larga": "Deporte de equipo en la cancha: pases, tiros y defensa. Aprende a "
                             "coordinarte con tus compañeros y a mantener el enfoque.",
        "beneficios": [
            "Mejora tu coordinación y tu salto.",
            "Aprendes a trabajar en equipo.",
            "Desarrolla tu enfoque y tu velocidad de reacción.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/basquetbol.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "futbol",
        "nombre": "Fútbol",
        "categoria": "En equipo",
        "descripcion": "Juega en equipo, entrena tu condición y comparte la pasión.",
        "descripcion_larga": "Juega en equipo, entrena tu condición física y comparte la pasión por "
                             "el deporte más popular de México.",
        "beneficios": [
            "Mejora tu resistencia y tu velocidad.",
            "Aprendes a jugar en equipo.",
            "Haces nuevos amigos en la cancha.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/futbol.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "voleibol",
        "nombre": "Voleibol",
        "categoria": "En equipo",
        "descripcion": "Coordinación y comunicación: juntos llegamos más lejos.",
        "descripcion_larga": "Deporte de red donde la coordinación y la comunicación lo son todo. "
                             "Ideal para aprender a confiar en tu equipo.",
        "beneficios": [
            "Mejora tus reflejos y tu salto.",
            "Aprendes a comunicarte con tu equipo.",
            "Bajo contacto físico: ideal para empezar.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/voleibol.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
    {
        "slug": "tocho-bandera",
        "nombre": "Tocho bandera",
        "categoria": "En equipo",
        "descripcion": "Futbol americano sin tacleo: velocidad y estrategia.",
        "descripcion_larga": "Futbol americano sin tacleo: en lugar de derribar, le quitas la bandera "
                             "a tu rival. Combina velocidad, estrategia y trabajo en equipo.",
        "beneficios": [
            "Mejora tu velocidad y tu agilidad.",
            "Aprendes a pensar en estrategias.",
            "Sin tacleo: menos riesgo de golpes.",
        ],
        "dias": POR_CONFIRMAR,
        "horario": POR_CONFIRMAR,
        "edades": POR_CONFIRMAR,
        "entrenador": POR_CONFIRMAR,
        "lugar": "Deportivo Tepalcates",
        "imagen": "deportes/tocho-bandera.jpg",
        "que_llevar": [
            {"nombre": POR_CONFIRMAR_COACH, "icono": "pregunta.svg"},
        ],
        "reglas": [POR_CONFIRMAR_COACH],
    },
]

# Filtros de la página de deportes: lo que va en la dirección (?tipo=...)
# y la categoría que le corresponde.
FILTROS = {
    "combate": "Combate",
    "equipo": "En equipo",
    "individual": "Individual",
}


def buscar_deporte(slug):
    """Regresa el deporte con ese slug, o None si no existe."""
    for deporte in DEPORTES:
        if deporte["slug"] == slug:
            return deporte
    return None


# ==========================================
# Preguntas del test "Encuentra tu deporte"
# ==========================================
#
# Cada pregunta tiene:
#   clave    -> nombre del campo en el formulario (name="...")
#   texto    -> la pregunta que se ve en la página
#   opciones -> las respuestas posibles. Cada opción tiene:
#       valor  -> lo que se manda a Flask (value="...")
#       texto  -> lo que se ve en el botón
#       puntos -> cuántos puntos gana cada deporte si eligen esta opción
#                 (se escribe el slug del deporte y sus puntos;
#                  los deportes que no aparecen ganan 0)
#
# Para agregar una pregunta, basta con copiar una de estas y cambiarla:
# la página y el cálculo en app.py se ajustan solos.

PREGUNTAS = [
    {
        "clave": "equipo",
        "texto": "¿Prefieres jugar en equipo o por tu cuenta?",
        "opciones": [
            {"valor": "equipo", "texto": "En equipo",
             "puntos": {"basquetbol": 2, "futbol": 2, "voleibol": 2, "tocho-bandera": 2}},
            {"valor": "solo", "texto": "Por mi cuenta",
             "puntos": {"wushu": 2, "taekwondo": 2, "karate": 2, "lima-lama": 2,
                        "box": 2, "natacion": 2, "atletismo": 2}},
            {"valor": "igual", "texto": "Me da igual",
             "puntos": {}},
        ],
    },
    {
        "clave": "contacto",
        "texto": "¿Qué tanto contacto físico te gusta?",
        "opciones": [
            {"valor": "mucho", "texto": "Mucho, no me asusta",
             "puntos": {"box": 2, "karate": 2, "taekwondo": 2, "lima-lama": 2,
                        "wushu": 1, "futbol": 1}},
            {"valor": "poco", "texto": "Un poco",
             "puntos": {"basquetbol": 2, "futbol": 1, "tocho-bandera": 2}},
            {"valor": "nada", "texto": "Prefiero nada de contacto",
             "puntos": {"natacion": 2, "atletismo": 2, "voleibol": 2, "wushu": 1}},
        ],
    },
    {
        "clave": "agua",
        "texto": "¿Te gusta estar en el agua?",
        "opciones": [
            {"valor": "si", "texto": "¡Sí, me encanta!",
             "puntos": {"natacion": 4}},
            {"valor": "tierra", "texto": "Prefiero tierra firme",
             "puntos": {"wushu": 1, "taekwondo": 1, "karate": 1, "lima-lama": 1, "box": 1,
                        "atletismo": 1, "basquetbol": 1, "futbol": 1, "voleibol": 1,
                        "tocho-bandera": 1}},
            {"valor": "igual", "texto": "Me da igual",
             "puntos": {}},
        ],
    },
    {
        "clave": "energia",
        "texto": "¿Cuánta energía tienes normalmente?",
        "opciones": [
            {"valor": "mucha", "texto": "Mucha, no me quedo quieto",
             "puntos": {"futbol": 2, "basquetbol": 2, "box": 2, "tocho-bandera": 2,
                        "atletismo": 1, "taekwondo": 1}},
            {"valor": "media", "texto": "Normal",
             "puntos": {"voleibol": 2, "karate": 1, "lima-lama": 1, "natacion": 1, "wushu": 1}},
            {"valor": "calma", "texto": "Soy más tranquilo",
             "puntos": {"wushu": 2, "natacion": 2, "karate": 1}},
        ],
    },
    {
        "clave": "flexibilidad",
        "texto": "¿Qué tan flexible eres (o quieres ser)?",
        "opciones": [
            {"valor": "mucha", "texto": "Mucho, me gusta estirarme",
             "puntos": {"wushu": 3, "taekwondo": 2, "karate": 1}},
            {"valor": "normal", "texto": "Normal",
             "puntos": {"lima-lama": 1, "natacion": 1, "voleibol": 1, "atletismo": 1}},
            {"valor": "poca", "texto": "No es lo mío",
             "puntos": {"box": 1, "futbol": 1, "basquetbol": 1, "tocho-bandera": 1}},
        ],
    },
    {
        "clave": "resistencia",
        "texto": "¿Aguantas mucho tiempo en movimiento?",
        "opciones": [
            {"valor": "mucha", "texto": "Sí, aguanto bastante",
             "puntos": {"atletismo": 2, "natacion": 2, "futbol": 2, "box": 1}},
            {"valor": "cortos", "texto": "Prefiero esfuerzos cortos",
             "puntos": {"basquetbol": 1, "voleibol": 1, "tocho-bandera": 1,
                        "karate": 1, "taekwondo": 1}},
            {"valor": "mejorar", "texto": "Poco, pero quiero mejorar",
             "puntos": {"atletismo": 1, "natacion": 1, "box": 1}},
        ],
    },
    {
        "clave": "ritmo",
        "texto": "¿Qué ritmo prefieres?",
        "opciones": [
            {"valor": "explosivo", "texto": "Explosivo: rápido y con fuerza",
             "puntos": {"box": 2, "taekwondo": 2, "basquetbol": 2, "tocho-bandera": 2,
                        "voleibol": 1, "atletismo": 1}},
            {"valor": "constante", "texto": "Constante: a mi propio paso",
             "puntos": {"natacion": 2, "atletismo": 2, "futbol": 1, "wushu": 1}},
        ],
    },
    {
        "clave": "artes",
        "texto": "¿Te interesan las artes marciales y su disciplina?",
        "opciones": [
            {"valor": "mucho", "texto": "¡Sí, mucho!",
             "puntos": {"wushu": 3, "taekwondo": 3, "karate": 3, "lima-lama": 3, "box": 1}},
            {"valor": "poco", "texto": "Un poco",
             "puntos": {"box": 2, "karate": 1, "lima-lama": 1}},
            {"valor": "no", "texto": "No mucho",
             "puntos": {"futbol": 1, "basquetbol": 1, "voleibol": 1, "tocho-bandera": 1,
                        "natacion": 1, "atletismo": 1}},
        ],
    },
    {
        # Según cómo se practica normalmente cada deporte
        # (falta confirmar los espacios reales del deportivo)
        "clave": "lugar",
        "texto": "¿Dónde prefieres entrenar?",
        "opciones": [
            {"valor": "afuera", "texto": "Al aire libre",
             "puntos": {"futbol": 2, "atletismo": 2, "tocho-bandera": 2,
                        "basquetbol": 1, "voleibol": 1}},
            {"valor": "techo", "texto": "Bajo techo",
             "puntos": {"karate": 2, "taekwondo": 2, "wushu": 2, "lima-lama": 2,
                        "box": 2, "natacion": 1}},
            {"valor": "igual", "texto": "Me da igual",
             "puntos": {}},
        ],
    },
    {
        "clave": "objetivo",
        "texto": "¿Qué buscas principalmente?",
        "opciones": [
            {"valor": "salud", "texto": "Cuidar mi salud",
             "puntos": {"natacion": 2, "atletismo": 2, "wushu": 1, "voleibol": 1}},
            {"valor": "convivir", "texto": "Convivir y hacer amigos",
             "puntos": {"futbol": 2, "voleibol": 2, "basquetbol": 2, "tocho-bandera": 2}},
            {"valor": "competir", "texto": "Competir",
             "puntos": {"box": 2, "taekwondo": 2, "atletismo": 1, "basquetbol": 1, "futbol": 1}},
            {"valor": "disciplina", "texto": "Ganar disciplina",
             "puntos": {"karate": 2, "wushu": 2, "lima-lama": 2, "taekwondo": 1, "box": 1}},
        ],
    },
]
