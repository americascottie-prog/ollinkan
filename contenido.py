# Contenido de las páginas que abren las 6 tarjetas de color del Inicio.
#
# Todos los datos vienen de estudios y encuestas reales. Cada dato lleva
# "fuente": el número de la fuente en la lista "fuentes" de su página
# (se ve como [1], [2]... y la lista completa va al final de la página).
#
# Las fotos todavía no existen. Cada página dice qué archivo busca; mientras
# no esté, se ve el recuadro rayado (.relleno) con el nombre del archivo.
# Para poner una foto, guárdala en static/img/ con ESE nombre exacto.


# ==========================================
# Fotos (todavía pendientes)
# ==========================================

# Fotos de los equipos del deportivo -> página /comunidad
# Carpeta: static/img/comunidad/
# "deporte" es el slug de datos.py: la foto lleva a la página de ese deporte.
FOTOS_COMUNIDAD = [
    {"archivo": "comunidad/equipo_futbol.jpg",        "titulo": "Equipo de Fútbol",        "deporte": "futbol"},         # 1
    {"archivo": "comunidad/equipo_basquetbol.jpg",    "titulo": "Equipo de Básquetbol",    "deporte": "basquetbol"},     # 2
    {"archivo": "comunidad/equipo_voleibol.jpg",      "titulo": "Equipo de Voleibol",      "deporte": "voleibol"},       # 3
    {"archivo": "comunidad/equipo_tocho_bandera.jpg", "titulo": "Equipo de Tocho bandera", "deporte": "tocho-bandera"},  # 4
    {"archivo": "comunidad/equipo_natacion.jpg",      "titulo": "Equipo de Natación",      "deporte": "natacion"},       # 5
    {"archivo": "comunidad/equipo_atletismo.jpg",     "titulo": "Equipo de Atletismo",     "deporte": "atletismo"},      # 6
    {"archivo": "comunidad/equipo_wushu.jpg",         "titulo": "Equipo de Wushu",         "deporte": "wushu"},          # 7
    {"archivo": "comunidad/equipo_taekwondo.jpg",     "titulo": "Equipo de Taekwondo",     "deporte": "taekwondo"},      # 8
    {"archivo": "comunidad/equipo_karate.jpg",        "titulo": "Equipo de Karate",        "deporte": "karate"},         # 9
    {"archivo": "comunidad/equipo_lima_lama.jpg",     "titulo": "Equipo de Lima Lama",     "deporte": "lima-lama"},      # 10
    {"archivo": "comunidad/equipo_box.jpg",           "titulo": "Equipo de Box",           "deporte": "box"},            # 11
]

# Fotos del Deportivo Tepalcates -> página /tepalcates
# Carpeta: static/img/tepalcates/
FOTOS_TEPALCATES = [
    {"archivo": "tepalcates/entrada.jpg",              "titulo": "Entrada del deportivo"},           # 1
    {"archivo": "tepalcates/vista_general.jpg",        "titulo": "Vista general"},                   # 2
    {"archivo": "tepalcates/alberca.jpg",              "titulo": "Alberca"},                         # 3
    {"archivo": "tepalcates/cancha_futbol.jpg",        "titulo": "Cancha de fútbol"},                # 4
    {"archivo": "tepalcates/canchas_basquetbol.jpg",   "titulo": "Canchas de básquetbol"},           # 5
    {"archivo": "tepalcates/cancha_voleibol.jpg",      "titulo": "Cancha de voleibol"},              # 6
    {"archivo": "tepalcates/pista_atletismo.jpg",      "titulo": "Pista de atletismo"},              # 7
    {"archivo": "tepalcates/area_artes_marciales.jpg", "titulo": "Área de artes marciales"},         # 8
    {"archivo": "tepalcates/area_box.jpg",             "titulo": "Área de box"},                     # 9
    {"archivo": "tepalcates/areas_verdes.jpg",         "titulo": "Áreas verdes"},                    # 10
]


# ==========================================
# Fuentes (se repiten en varias páginas)
# ==========================================

F_OMS_ACTIVIDAD = {
    "cita": "Organización Mundial de la Salud (2026). Actividad física. Nota descriptiva.",
    "url": "https://www.who.int/es/news-room/fact-sheets/detail/physical-activity",
}
F_OMS_DIRECTRICES = {
    "cita": "Organización Mundial de la Salud (2020). Directrices de la OMS sobre actividad física y comportamientos sedentarios.",
    "url": "https://www.who.int/publications/i/item/9789240015128",
}
F_LEE = {
    "cita": "Lee, I-M. y col. (2012). Effect of physical inactivity on major non-communicable diseases worldwide. The Lancet, 380, 219-229.",
    "url": "https://pubmed.ncbi.nlm.nih.gov/22818936/",
}
F_MOPRADEF = {
    "cita": "INEGI (2026). Módulo de Práctica Deportiva y Ejercicio Físico (MOPRADEF) 2025. Principales resultados.",
    "url": "https://www.inegi.org.mx/contenidos/programas/mopradef/doc/resultados_mopradef_2025.pdf",
}
F_CHEKROUD = {
    "cita": "Chekroud, S. R. y col. (2018). Association between physical exercise and mental health in 1.2 million individuals in the USA. The Lancet Psychiatry, 5(9), 739-746.",
    "url": "https://doi.org/10.1016/S2215-0366(18)30227-X",
}
F_SINGH = {
    "cita": "Singh, B. y col. (2023). Effectiveness of physical activity interventions for improving depression, anxiety and distress: an overview of systematic reviews. British Journal of Sports Medicine, 57, 1203-1209.",
    "url": "https://doi.org/10.1136/bjsports-2022-106195",
}
F_SCHUCH = {
    "cita": "Schuch, F. B. y col. (2018). Physical Activity and Incident Depression: A Meta-Analysis of Prospective Cohort Studies. American Journal of Psychiatry, 175(7), 631-648.",
    "url": "https://pubmed.ncbi.nlm.nih.gov/29690792/",
}
F_OMS_ADOLESCENTES = {
    "cita": "Organización Mundial de la Salud (2025). Salud mental del adolescente. Nota descriptiva.",
    "url": "https://www.who.int/es/news-room/fact-sheets/detail/adolescent-mental-health",
}
F_ENCODAT = {
    "cita": "Instituto Nacional de Salud Pública y CONASAMA (2025). Encuesta Nacional de Consumo de Drogas, Alcohol y Tabaco (ENCODAT) 2025. Resumen ejecutivo.",
    "url": "https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2025/doctos/informes/251223_ENCODAT__ResumenEjecutivo.pdf",
}
F_KWAN = {
    "cita": "Kwan, M. y col. (2014). Sport participation and alcohol and illicit drug use in adolescents and young adults: a systematic review of longitudinal studies. Addictive Behaviors, 39(3), 497-506.",
    "url": "https://pubmed.ncbi.nlm.nih.gov/24290876/",
}
F_ISLANDIA = {
    "cita": "Kristjansson, A. L. y col. (2020). Development and Guiding Principles of the Icelandic Model for Preventing Adolescent Substance Use. Health Promotion Practice, 21(1), 62-69.",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6918020/",
}
F_REYKJAVIK = {
    "cita": "Universidad de Reikiavik (Islandia). How Iceland lowered teenage substance use.",
    "url": "https://en.ru.is/news/how-iceland-lowered-teenage-substance-use-by-37",
}

# Teléfono de ayuda (se muestra en Fortalece tu mente y Previene adicciones)
AYUDA = {
    "titulo": "¿Necesitas hablar con alguien?",
    "texto": "La Línea de la Vida es gratuita, confidencial y atiende las 24 horas, todos los días: "
             "orientación sobre salud mental y consumo de sustancias. En una emergencia, llama al 911.",
    "telefono": "800 911 2000",
    "fuente": "CONASAMA, Secretaría de Salud",
    "url": "https://www.gob.mx/conasama",
}


# ==========================================
# Página: Mejora tu salud (/salud)
# ==========================================
# Secciones que puede tener una página (todas son opcionales):
#   cifras          -> números grandes
#   beneficios      -> tarjetas con un beneficio cada una
#   pasos           -> infografía: pasos numerados con flechas
#   barras          -> tabla con barras (un valor por fila)
#   comparacion     -> tabla con barras (dos años por fila)
#   recomendaciones -> lista de recomendaciones
#   nota            -> recuadro con una aclaración importante

PAGINA_SALUD = {
    "clave": "salud",
    "titulo": "Mejora tu salud",
    "color": "#B5176E",
    "icono": "salud.svg",
    "intro": "Moverte con regularidad protege tu corazón, tus huesos y tus músculos, "
             "y baja el riesgo de varias enfermedades. Esto es lo que dicen los estudios.",
    "cifras": [
        {"numero": "20-30 %", "texto": "más riesgo de morir tienen las personas que no se mueven lo suficiente, comparadas con las activas.", "fuente": 1},
        {"numero": "86 %", "texto": "de los adolescentes del mundo no hace la actividad física recomendada.", "fuente": 1},
        {"numero": "5.3 millones", "texto": "de muertes prematuras en el mundo (el 9 %) se relacionaron con la falta de actividad física en 2008.", "fuente": 3},
        {"numero": "41.7 %", "texto": "de las personas de 12 años y más en México hace deporte o ejercicio en su tiempo libre.", "fuente": 4},
    ],
    "beneficios": [
        {"titulo": "Corazón más fuerte", "texto": "Baja el riesgo de enfermedades del corazón y de presión alta (hipertensión).", "fuente": 1},
        {"titulo": "Menos diabetes", "texto": "Reduce el riesgo de diabetes tipo 2. En el mundo, cerca del 7 % de la carga de esta enfermedad se debe a la falta de ejercicio.", "fuente": 3},
        {"titulo": "Menos cáncer", "texto": "Baja el riesgo de algunos tipos de cáncer. Cerca del 10 % de la carga del cáncer de mama y de colon se debe a la falta de ejercicio.", "fuente": 3},
        {"titulo": "Huesos y músculos", "texto": "En niñas, niños y adolescentes mejora la salud de los huesos y del corazón, y reduce la grasa corporal.", "fuente": 1},
        {"titulo": "Mejor sueño", "texto": "Las personas activas duermen mejor.", "fuente": 1},
        {"titulo": "Menos caídas", "texto": "En personas adultas y mayores reduce las caídas.", "fuente": 1},
    ],
    "barras": {
        "titulo": "¿Quién se ejercita en México?",
        "descripcion": "Porcentaje de personas que hace deporte o ejercicio en su tiempo libre (2025).",
        "escala": 100,
        "filas": [
            {"etiqueta": "Jóvenes de 12 a 19 años", "valor": 52.7},
            {"etiqueta": "Hombres de 12 años y más", "valor": 46.7},
            {"etiqueta": "Total, 12 años y más", "valor": 41.7},
            {"etiqueta": "Mujeres de 12 años y más", "valor": 37.4},
        ],
        "pie": "De las personas que sí se ejercitan, solo el 57.9 % lo hace lo suficiente para obtener beneficios. "
               "La razón principal para no hacerlo es el cansancio o la falta de tiempo por trabajo o estudio (32.2 %).",
        "fuente": 4,
    },
    "recomendaciones": {
        "titulo": "¿Cuánto ejercicio se recomienda?",
        "lista": [
            {"texto": "Niñas, niños y adolescentes (5 a 17 años): al menos 60 minutos al día de actividad moderada a intensa, en promedio.", "fuente": 2},
            {"texto": "Personas adultas: de 150 a 300 minutos a la semana de actividad moderada (o de 75 a 150 de actividad intensa).", "fuente": 2},
            {"texto": "Ejercicios de fuerza para los músculos al menos 2 días a la semana (adultos) o 3 días (niños y adolescentes).", "fuente": 2},
            {"texto": "Cualquier movimiento cuenta: un poco es mejor que nada.", "fuente": 2},
        ],
    },
    "fuentes": [F_OMS_ACTIVIDAD, F_OMS_DIRECTRICES, F_LEE, F_MOPRADEF],
}


# ==========================================
# Página: Fortalece tu mente (/salud-mental)
# ==========================================

PAGINA_MENTE = {
    "clave": "mente",
    "titulo": "Fortalece tu mente",
    "color": "#B45309",
    "icono": "estrella.svg",
    "intro": "El ejercicio no solo cuida tu cuerpo: también baja el estrés y la ansiedad, "
             "mejora tu ánimo y te ayuda a dormir mejor.",
    "cifras": [
        {"numero": "43 %", "texto": "menos días de mala salud mental al mes tuvieron las personas que se ejercitan (1.5 días menos), en un estudio con 1.2 millones de personas.", "fuente": 1},
        {"numero": "17 %", "texto": "menos probabilidad de desarrollar depresión tienen las personas muy activas, según 49 estudios con 266,939 personas.", "fuente": 3},
        {"numero": "1 de cada 7", "texto": "adolescentes de 10 a 19 años en el mundo vive con algún problema de salud mental.", "fuente": 4},
        {"numero": "10 %", "texto": "de los adolescentes de 12 a 17 años en México presentó malestar psicológico en 2025 (13.2 % de las mujeres).", "fuente": 5},
    ],
    "beneficios": [
        {"titulo": "Menos estrés y ansiedad", "texto": "La actividad física reduce los síntomas de ansiedad y de malestar psicológico.", "fuente": 2},
        {"titulo": "Mejor ánimo", "texto": "Reduce los síntomas de depresión. El efecto es parecido o un poco mayor que el de la terapia psicológica o los medicamentos.", "fuente": 2},
        {"titulo": "Duermes mejor", "texto": "Las personas activas tienen mejor sueño.", "fuente": 6},
        {"titulo": "Piensas mejor", "texto": "Mejora la salud cognitiva: atención, memoria y aprendizaje.", "fuente": 6},
        {"titulo": "Mejor en equipo", "texto": "Los deportes en equipo fueron los que más se relacionaron con menos días malos: 22 % menos.", "fuente": 1},
        {"titulo": "Más intensidad, más efecto", "texto": "El ejercicio más intenso dio mejores resultados, y los programas cortos (12 semanas o menos) fueron muy efectivos.", "fuente": 2},
    ],
    "barras": {
        "titulo": "¿Qué deporte ayuda más a la mente?",
        "descripcion": "Cuántos días de mala salud mental menos al mes tuvo cada grupo, comparado con quien no hace ejercicio.",
        "escala": 25,
        "filas": [
            {"etiqueta": "Deportes en equipo", "valor": 22.3},
            {"etiqueta": "Ciclismo", "valor": 21.6},
            {"etiqueta": "Ejercicio aeróbico o gimnasio", "valor": 20.1},
            {"etiqueta": "Tipo de ejercicio con menor efecto (aun así ayudó)", "valor": 11.8},
        ],
        "pie": "Todos los tipos de ejercicio se relacionaron con menos días de mala salud mental que no hacer ejercicio.",
        "fuente": 1,
    },
    "recomendaciones": {
        "titulo": "Para empezar",
        "lista": [
            {"texto": "Cualquier tipo de ejercicio ayuda: escoge el que más disfrutes.", "fuente": 1},
            {"texto": "Prueba un deporte en equipo: fueron los que más se relacionaron con una mejor salud mental.", "fuente": 1},
            {"texto": "Si puedes, súbele un poco a la intensidad: el ejercicio más intenso dio mejores resultados.", "fuente": 2},
            {"texto": "Cuida también tu sueño: la adolescencia es clave para crear buenos hábitos de sueño y ejercicio.", "fuente": 4},
        ],
    },
    "nota": "El ejercicio ayuda mucho, pero no sustituye la ayuda profesional. "
            "Si te sientes mal por varias semanas, habla con alguien de confianza o con un especialista.",
    "ayuda": AYUDA,
    "fuentes": [F_CHEKROUD, F_SINGH, F_SCHUCH, F_OMS_ADOLESCENTES, F_ENCODAT, F_OMS_ACTIVIDAD],
}


# ==========================================
# Página: Previene adicciones (/prevencion)
# ==========================================

PAGINA_PREVENCION = {
    "clave": "prevencion",
    "titulo": "El deporte previene adicciones",
    "color": "#6D28D9",
    "icono": "escudo.svg",
    "intro": "Hacer deporte en un grupo, con un entrenador y con metas, protege a las y los "
             "jóvenes del consumo de drogas. Aquí te explicamos cómo, con datos de México y del mundo.",
    "cifras": [
        {"numero": "4.1 %", "texto": "de los adolescentes de 12 a 17 años en México ha probado drogas ilegales alguna vez (2025).", "fuente": 1},
        {"numero": "13.2 años", "texto": "es la edad a la que, en promedio, los adolescentes en México empiezan a tomar alcohol (2025).", "fuente": 1},
        {"numero": "80 %", "texto": "de los estudios revisados encontró que hacer deporte se relaciona con menos consumo de drogas ilegales.", "fuente": 2},
        {"numero": "42 % → 5 %", "texto": "bajó en Islandia la proporción de jóvenes de 15 y 16 años que se emborrachó en el último mes (1998 a 2016).", "fuente": 4},
    ],
    "pasos": {
        "titulo": "¿Cómo protege el deporte?",
        "descripcion": "El modelo de Islandia, que bajó el consumo en sus jóvenes, se basa en estos factores de protección:",
        "lista": [
            {"titulo": "Tiempo ocupado", "texto": "Deporte y actividades organizadas después de la escuela, con horario y con un adulto a cargo."},
            {"titulo": "Familias presentes", "texto": "Más tiempo con la familia, que sabe dónde y con quién están sus hijos."},
            {"titulo": "Menos tiempo sin supervisión", "texto": "Menos horas en la calle sin nada que hacer, sobre todo de noche."},
            {"titulo": "Comunidad unida", "texto": "Escuelas, familias, deportivos y gobierno trabajan juntos con datos de encuestas a los jóvenes."},
        ],
        "fuente": 3,
    },
    "comparacion": {
        "titulo": "Adolescentes en México: 2016 contra 2025",
        "descripcion": "Porcentaje de jóvenes de 12 a 17 años (ENCODAT).",
        "escala": 40,
        "columna_a": "2016",
        "columna_b": "2025",
        "filas": [
            {"etiqueta": "Ha tomado alcohol alguna vez", "a": 39.8, "b": 33.9},
            {"etiqueta": "Consumo excesivo de alcohol en el último año", "a": 15.2, "b": 6.3},
            {"etiqueta": "Ha probado drogas ilegales alguna vez", "a": 6.2, "b": 4.1},
            {"etiqueta": "Fumó tabaco en el último mes", "a": 4.9, "b": 2.0},
            {"etiqueta": "Usó cigarro electrónico en el último mes", "a": 1.1, "b": 3.1},
        ],
        "pie": "Casi todo bajó, pero el cigarro electrónico casi se triplicó y la edad para empezar a tomar alcohol bajó de 13.6 a 13.2 años.",
        "fuente": 1,
    },
    "barras": {
        "titulo": "Islandia: más deporte, menos consumo",
        "descripcion": "Jóvenes que hacen deporte organizado 4 veces por semana o más.",
        "escala": 50,
        "filas": [
            {"etiqueta": "Año 2000", "valor": 26},
            {"etiqueta": "Año 2016", "valor": 37},
        ],
        "pie": "El deporte fue una parte del plan, junto con más tiempo en familia y acuerdos de la comunidad. "
               "Los estudios no prueban que el deporte solo haya causado la baja: funcionó todo junto.",
        "fuente": 3,
    },
    "nota": "Ojo: la misma revisión de estudios encontró que, en muchos casos, los jóvenes deportistas "
            "tomaban MÁS alcohol (en 14 de 17 estudios). "
            "Por eso no basta con hacer deporte: importa que el ambiente del equipo y del deportivo sea libre de alcohol y drogas.",
    "nota_fuente": 2,
    "ayuda": AYUDA,
    "fuentes": [F_ENCODAT, F_KWAN, F_ISLANDIA, F_REYKJAVIK],
}


# ==========================================
# Galerías: Conoce la comunidad y Conoce el Tepalcates
# ==========================================

PAGINA_COMUNIDAD = {
    "titulo": "Conoce la comunidad",
    "color": "#1D5FD6",
    "icono": "comunidad.svg",
    "intro": "Estos son los equipos que entrenan en el Deportivo Tepalcates. "
             "Toca una foto para conocer su deporte, sus horarios y cómo inscribirte.",
    "fotos": FOTOS_COMUNIDAD,
}

PAGINA_TEPALCATES = {
    "titulo": "Conoce el Tepalcates",
    "color": "#A21CAF",
    "icono": "ubicacion.svg",
    "intro": "Un espacio público para crecer, compartir y lograr más, en Tepalcates, Chimalhuacán.",
    "datos": [
        {"etiqueta": "Dirección", "valor": "[POR CONFIRMAR]"},
        {"etiqueta": "Horario", "valor": "Abierto de lunes a viernes y sábados"},
        {"etiqueta": "Disciplinas", "valor": "11 deportes"},
        {"etiqueta": "Costo", "valor": "[POR CONFIRMAR]"},
    ],
    "fotos": FOTOS_TEPALCATES,
}
