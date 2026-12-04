# La ruta de la mariposa de la bienvenida.
#
# Idea: la mariposa sigue una línea curva dibujada (como un trazo en papel).
# El CSS la mueve sobre esa línea siempre a la misma velocidad.
# Aquí, en Python, armamos esa línea y calculamos:
#   - cuánto mide (para saber cuánto tarda el vuelo),
#   - en qué segundo pasa por cada letra (para que la letra aparezca justo ahí).
#
# Medidas: todo está en píxeles con el logo a su tamaño completo
# (letras de 124 px). En pantallas chicas el CSS achica todo el logo con "zoom",
# así que la ruta se achica junto con él.
#
# Coordenadas: (0, 0) es la esquina de arriba a la izquierda del lugar donde
# se posa la mariposa. x crece hacia la derecha y y crece hacia ABAJO.

# math trae raíz cuadrada, pi, etc. random escoge al azar. Los dos vienen con Python.
import math
import random

# Velocidad del vuelo, en píxeles por segundo. Es la misma todo el tiempo.
VELOCIDAD = 520

# Momento en que empieza a volar (en segundos), igual que en estilos.css
INICIO_VUELO = 0.3

# Centro del lugar donde se posa (el lugar mide 1.9 x 124 = 236 px)
CENTRO = (118, 118)

# Punto donde todas las rutas hacen su vuelta en círculo antes de las letras
# (abajo a la izquierda del nombre). Desde ahí sigue recto por las letras.
ANTES_DE_LAS_LETRAS = (-330, 310)
RADIO_VUELTA = 90

# Centro de cada letra de OLLINKAN (x en píxeles). Las letras están a la altura y = 316
# (medido en el navegador); la mariposa pasa un poquito arriba, en y = 310.
CENTROS_LETRAS = [-140, -65, 8, 61, 120, 201, 287, 373]

# Las rutas de entrada: de dónde sale y cómo se curva hasta el punto de la vuelta.
# "inicio" está fuera de la pantalla. "c1" y "c2" son los puntos que "jalan"
# la curva (como en los programas de dibujo).
SALIDAS = [
    {"nombre": "arriba a la izquierda", "inicio": (-700, -260), "c1": (-300, -300), "c2": (-750, 310)},
    {"nombre": "arriba a la derecha",   "inicio": (900, -260),  "c1": (200, -400),  "c2": (-900, 150)},
    {"nombre": "abajo a la izquierda",  "inicio": (-700, 820),  "c1": (-100, 700),  "c2": (-700, 310)},
    {"nombre": "abajo a la derecha",    "inicio": (900, 820),   "c1": (300, 1000),  "c2": (-800, 500)},
    {"nombre": "desde arriba",          "inicio": (100, -320),  "c1": (400, 0),     "c2": (-700, 100)},
    {"nombre": "desde la izquierda",    "inicio": (-760, 150),  "c1": (-400, -150), "c2": (-600, 500)},
    {"nombre": "desde la derecha",      "inicio": (960, 100),   "c1": (400, -200),  "c2": (-700, 600)},
]

# El final es igual para todas: pasa RECTO por las letras, sube dando
# una vuelta por la derecha y baja en espiral hasta su lugar.
TRAMOS_FINALES = [
    ("linea", (420, 310)),
    ("curva", (600, 310), (620, 80), (440, 40)),
    ("curva", (280, 5), (120, -40), (20, 60)),
    ("curva", (-60, 140), (60, 240), (160, 190)),
    ("curva", (220, 160), (180, 100), CENTRO),
]


def distancia(a, b):
    """Distancia en línea recta entre dos puntos (teorema de Pitágoras)."""
    return math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)


def punto_curva(p0, p1, p2, p3, t):
    """Punto de la curva (de Bézier) cuando vamos en la parte t (0 = inicio, 1 = final)."""
    u = 1 - t
    x = u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0]
    y = u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]
    return (x, y)


def largo_curva(p0, p1, p2, p3):
    """Cuánto mide una curva: la partimos en 60 pedacitos rectos y los sumamos."""
    largo = 0
    anterior = p0
    for i in range(1, 61):
        punto = punto_curva(p0, p1, p2, p3, i / 60)
        largo = largo + distancia(anterior, punto)
        anterior = punto
    return largo


def armar_tramos(inicio, tramos):
    """Convierte una lista de tramos en texto de ruta (como el atributo "d" de SVG)
    y suma lo que mide. Regresa (texto, largo, punto_final)."""
    texto = ""
    largo = 0
    actual = inicio

    for tramo in tramos:
        if tramo[0] == "linea":
            fin = tramo[1]
            texto = texto + " L {} {}".format(fin[0], fin[1])
            largo = largo + distancia(actual, fin)
            actual = fin

        elif tramo[0] == "curva":
            c1, c2, fin = tramo[1], tramo[2], tramo[3]
            texto = texto + " C {} {}, {} {}, {} {}".format(c1[0], c1[1], c2[0], c2[1], fin[0], fin[1])
            largo = largo + largo_curva(actual, c1, c2, fin)
            actual = fin

        elif tramo[0] == "vuelta":
            # Un círculo completo hacia arriba, en dos medias vueltas ("A" = arco).
            # Empieza y termina en el mismo punto, avanzando hacia la derecha.
            r = tramo[1]
            x, y = actual
            texto = texto + " A {r} {r} 0 1 0 {x} {y2} A {r} {r} 0 1 0 {x} {y}".format(r=r, x=x, y=y, y2=y - 2 * r)
            largo = largo + 2 * math.pi * r

    return texto, largo, actual


def ruta_al_azar():
    """Escoge una salida al azar y regresa todo lo que necesita la plantilla:
        ruta     -> texto para el CSS (offset-path)
        duracion -> segundos que dura el vuelo
        retrasos -> segundo en que aparece cada letra
    """
    salida = random.choice(SALIDAS)

    # 1. Entrada: curva desde fuera de la pantalla y una vuelta en círculo
    tramos_entrada = [
        ("curva", salida["c1"], salida["c2"], ANTES_DE_LAS_LETRAS),
        ("vuelta", RADIO_VUELTA),
    ]
    texto_1, largo_entrada, punto = armar_tramos(salida["inicio"], tramos_entrada)

    # 2. Final: recto por las letras y en espiral hasta su lugar
    texto_2, largo_final, punto = armar_tramos(punto, TRAMOS_FINALES)

    inicio = salida["inicio"]
    ruta = "M {} {}".format(inicio[0], inicio[1]) + texto_1 + texto_2
    largo_total = largo_entrada + largo_final

    # tiempo = distancia / velocidad
    duracion = largo_total / VELOCIDAD

    # Cada letra aparece cuando la mariposa llega a ella (+ 0.05 s, para que
    # aparezca justo DETRÁS de ella). Después de la vuelta va recto por las letras,
    # así que la distancia hasta cada letra es fácil de sacar.
    retrasos = []
    for x_letra in CENTROS_LETRAS:
        distancia_hasta_letra = largo_entrada + (x_letra - ANTES_DE_LAS_LETRAS[0])
        segundo = INICIO_VUELO + distancia_hasta_letra / VELOCIDAD + 0.05
        retrasos.append(round(segundo, 2))

    return {
        "nombre": salida["nombre"],
        "ruta": ruta,
        "duracion": round(duracion, 2),
        "retrasos": retrasos,
    }
