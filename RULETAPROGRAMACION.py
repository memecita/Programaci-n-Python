import tkinter as tk
import random

FONDO_PRINCIPAL = "#EAEDF3"
COLOR_CARD = "#FFFFFF"
TEXTO_PRINCIPAL = "#2B2D42"
TEXTO_SUAVE = "#4A4E69"

ROJO_PASTEL = "#ECA0A0"
NARANJA_PASTEL = "#ECC987"
AMARILLO_PASTEL = "#EFE58A"
VERDE_PASTEL = "#9DF3B1"
CELESTE_PASTEL = "#9ED9F0"
LAVANDA_PASTEL = "#C190DB"
ROSA_PASTEL = "#F3ACE7"

COLORES_RESPUESTAS = [CELESTE_PASTEL, VERDE_PASTEL, LAVANDA_PASTEL, ROSA_PASTEL]

VERDE_EXITO = "#2B8A3E"
ROJO_ERROR = "#C92A2A"

VERDE_EXITOO = "#5BBE6F"
ROJO_ERRORR = "#C66363"

preguntas = {
    "Programación": [
        {
            "pregunta": "¿Qué función de Python permite mostrar un mensaje en la consola?",
            "opciones": [
                "print('Hola')",
                "input('Hola')",
                "return 'Hola'",
                "type('Hola')"
            ],
            "respuesta": "print('Hola')",
            "pista": "Pensá en la instrucción que muestra información en pantalla, en lugar de solicitar datos o devolver un valor.",
            "explicacion": {
                "correcta": "print() muestra información en la consola. Por ejemplo, print('Hola') muestra la palabra Hola.",
                "incorrectas": {
                    "input('Hola')": "input() presenta un mensaje y espera que el usuario escriba información. No se utiliza principalmente para mostrar resultados.",
                    "return 'Hola'": "return devuelve un valor desde una función. No muestra automáticamente ese valor en la consola.",
                    "type('Hola')": "type() permite conocer el tipo de dato de un valor. En este caso, informa que se trata de una cadena de texto."
                }
            }
        },
        {
            "pregunta": "¿Qué operador de Python permite comprobar si solo dos valores son iguales?",
            "opciones": [
                "==",
                "=",
                "!=",
                ">="
            ],
            "respuesta": "==",
            "pista": "No confundas el símbolo que asigna un valor a una variable con el que compara dos valores.",
            "explicacion": {
                "correcta": "El operador == compara dos valores y devuelve True si son iguales. Por ejemplo, 5 == 5 es verdadero.",
                "incorrectas": {
                    "=": "El signo = asigna un valor a una variable. Por ejemplo, edad = 18 guarda el valor 18.",
                    "!=": "El operador != comprueba si dos valores son diferentes, no si son iguales.",
                    ">=": "El operador >= comprueba si un valor es mayor o igual que otro."
                }
            }
        },
        {
            "pregunta": "¿Qué función permite ingresar datos escritos por el usuario en Python?",
            "opciones": [
                "input()",
                "print()",
                "len()",
                "type()"
            ],
            "respuesta": "input()",
            "pista": "Es la función que suele utilizarse cuando el programa necesita que alguien escriba su nombre o responda una pregunta.",
            "explicacion": {
                "correcta": "input() permite recibir información ingresada por teclado. Por ejemplo, nombre = input('¿Cómo te llamás? ').",
                "incorrectas": {
                    "print()": "print() muestra información en pantalla, pero no recibe directamente los datos que escribe el usuario.",
                    "len()": "len() devuelve la longitud de una secuencia, como la cantidad de caracteres de un texto.",
                    "type()": "type() permite identificar el tipo de dato de un valor, pero no solicita información al usuario."
                }
            }
        }
    ],

    "POO": [
        {
            "pregunta": "En programación orientada a objetos, ¿qué función cumple un método?",
            "opciones": [
                "Define un comportamiento que puede ejecutar un objeto",
                "Almacena exclusivamente los datos de una clase",
                "Crea automáticamente una base de datos",
                "Repite instrucciones siempre que una condición sea verdadera"
            ],
            "respuesta": "Define un comportamiento que puede ejecutar un objeto",
            "pista": "Pensá en las acciones que puede realizar un objeto, como caminar, encenderse o mostrar información.",
            "explicacion": {
                "correcta": "Un método es una función definida dentro de una clase que representa un comportamiento. Por ejemplo, una clase Auto podría tener un método arrancar().",
                "incorrectas": {
                    "Almacena exclusivamente los datos de una clase": "Los atributos representan datos o características. Los métodos representan comportamientos, aunque también pueden consultar o modificar atributos.",
                    "Crea automáticamente una base de datos": "Un método puede trabajar con una base de datos si está programado para hacerlo, pero esa no es su función general.",
                    "Repite instrucciones siempre que una condición sea verdadera": "Eso describe un bucle while. Un método es una función asociada a una clase."
                }
            }
        },
        {
            "pregunta": "¿Qué palabra reservada se utiliza para definir una clase en Python?",
            "opciones": [
                "class",
                "def",
                "return",
                "import"
            ],
            "respuesta": "class",
            "pista": "Escribí mentalmente cómo comenzarías a definir una clase llamada Persona en Python.",
            "explicacion": {
                "correcta": "class permite definir una clase. Por ejemplo: class Persona: seguido del contenido de la clase.",
                "incorrectas": {
                    "def": "def se utiliza para definir funciones y métodos, no para declarar una clase.",
                    "return": "return devuelve un valor desde una función. No declara clases.",
                    "import": "import permite importar módulos o elementos de otros módulos para utilizarlos en el programa."
                }
            }
        },
        {
            "pregunta": "¿Qué representa un atributo de un objeto?",
            "opciones": [
                "Un dato o característica del objeto",
                "Una instrucción que siempre repite el programa",
                "Un error que impide ejecutar el código",
                "Una pregunta enviada a una base de datos"
            ],
            "respuesta": "Un dato o característica del objeto",
            "pista": "Pensá en las características de una persona: su nombre, edad o altura.",
            "explicacion": {
                "correcta": "Un atributo representa un dato o característica de una clase u objeto. Por ejemplo, una Persona puede tener nombre y edad.",
                "incorrectas": {
                    "Una instrucción que siempre repite el programa": "Eso se relaciona con los bucles, como for y while. Un atributo almacena o representa información.",
                    "Un error que impide ejecutar el código": "Un error es un problema del programa, no una característica de un objeto.",
                    "Una pregunta enviada a una base de datos": "Eso puede describir una consulta. Un atributo representa información asociada a un objeto."
                }
            }
        }
    ],

    "SWI-Prolog": [
        {
            "pregunta": "¿Qué paradigma de programación implementa SWI-Prolog?",
            "opciones": [
                "Prolog, basado en programación lógica",
                "Python, basado exclusivamente en programación procedural",
                "Java, basado en programación orientada a objetos",
                "C++, basado en programación de propósito general"
            ],
            "respuesta": "Prolog, basado en programación lógica",
            "pista": "El nombre SWI-Prolog contiene el nombre del lenguaje que implementa.",
            "explicacion": {
                "correcta": "SWI-Prolog es una implementación del lenguaje Prolog, utilizado para representar conocimiento mediante hechos, reglas y consultas.",
                "incorrectas": {
                    "Python, basado exclusivamente en programación procedural": "SWI-Prolog no es una implementación de Python. Además, Python admite varios paradigmas de programación.",
                    "Java, basado en programación orientada a objetos": "Java es un lenguaje diferente. SWI-Prolog implementa Prolog.",
                    "C++, basado en programación de propósito general": "C++ es otro lenguaje de propósito general, pero no es el lenguaje implementado por SWI-Prolog."
                }
            }
        },
        {
            "pregunta": "¿Cuáles son elementos fundamentales de un programa en Prolog?",
            "opciones": [
                "Hechos, reglas y consultas",
                "Clases, objetos y constructores exclusivamente",
                "Etiquetas HTML y hojas de estilo",
                "Variables, bucles for y funciones print como elementos obligatorios"
            ],
            "respuesta": "Hechos, reglas y consultas",
            "pista": "Pensá en cómo se representa el conocimiento y cómo se hacen preguntas sobre él en Prolog.",
            "explicacion": {
                "correcta": "Los hechos representan información, las reglas expresan relaciones o condiciones y las consultas permiten preguntar qué puede deducirse.",
                "incorrectas": {
                    "Clases, objetos y constructores exclusivamente": "Estos conceptos se asocian especialmente con la programación orientada a objetos. No describen los elementos fundamentales de Prolog.",
                    "Etiquetas HTML y hojas de estilo": "HTML y CSS se utilizan principalmente para estructurar y presentar páginas web.",
                    "Variables, bucles for y funciones print como elementos obligatorios": "Esos términos no describen los elementos fundamentales de Prolog. El lenguaje se basa principalmente en hechos, reglas y consultas."
                }
            }
        },
        {
            "pregunta": "¿Qué significa esta regla de Prolog? abuelo(X, Z) :- padre(X, Y), padre(Y, Z).",
            "opciones": [
                "X es abuelo de Z si X es padre de Y e Y es padre de Z",
                "X es padre de Z únicamente si X es igual a Y",
                "Z es abuelo de X si Z e X son personas",
                "Todos los individuos son abuelos sin importar las relaciones"
            ],
            "respuesta": "X es abuelo de Z si X es padre de Y e Y es padre de Z",
            "pista": "La parte anterior a :- es lo que la regla permite demostrar. La parte posterior indica las condiciones que deben cumplirse.",
            "explicacion": {
                "correcta": "La regla indica que X es abuelo de Z cuando existe una persona Y tal que X es padre de Y e Y es padre de Z. La variable Y conecta las dos relaciones.",
                "incorrectas": {
                    "X es padre de Z únicamente si X es igual a Y": "La regla no afirma que X seja igual a Y. Y representa una persona intermedia entre X y Z.",
                    "Z es abuelo de X si Z e X son personas": "La relación está escrita como abuelo(X, Z), no abuelo(Z, X). Además, ser personas no alcanza para demostrar la relación.",
                    "Todos los individuos son abuelos sin importar las relaciones": "La regla exige que se cumplan dos relaciones de paternidad. No declara que todas las personas sean abuelos."
                }
            }
        }
    ]
}

temas = list(preguntas.keys())
tema_actual = None
pregunta_actual = None

girando_tema = False
girando_pregunta = False
puntos = 0

preguntas_usadas = {tema: [] for tema in temas}
puntos_por_tema = {tema: 0 for tema in temas}

def mostrar_explicacion(titulo_texto, contenido):
    cuadro_titulo.config(text=titulo_texto)
    cuadro_contenido.config(state="normal")
    cuadro_contenido.delete("1.0", tk.END)
    cuadro_contenido.insert(tk.END, contenido)
    cuadro_contenido.config(state="disabled")

def girar_ruleta_tema():
    global girando_tema
    if girando_tema or girando_pregunta:
        return

    girando_tema = True
    boton_tema.config(state="disabled")
    boton_pregunta.config(state="disabled")

    resultado_tema.config(text="GIRANDO...")
    mensaje.config(text="")

    mostrar_explicacion(
        "Eligiendo tema",
        "La ruleta está girando.\n\n"
        "Cuando termine, podrás elegir una pregunta del tema seleccionado."
    )
    animar_ruleta_tema(0)

def animar_ruleta_tema(contador):
    global tema_actual, girando_tema

    if contador < 20:
        resultado_tema.config(text=random.choice(temas))
        ventana.after(60 + contador * 5, lambda: animar_ruleta_tema(contador + 1))
        return

    disponibles = [
        tema for tema in temas
        if len(preguntas_usadas[tema]) < len(preguntas[tema])
    ]

    if not disponibles:
        resultado_tema.config(text="¡JUEGO TERMINADO!")
        resultado_pregunta.config(text="FIN DEL JUEGO")

        mayor_puntaje = max(puntos_por_tema.values())
        mejores = [
            tema for tema, puntaje in puntos_por_tema.items()
            if puntaje == mayor_puntaje
        ]

        if len(mejores) == 1:
            texto_final = f"Mejor tema: {mejores[0]} | Puntos: {mayor_puntaje}"
        else:
            texto_final = f"Empate entre: {', '.join(mejores)} | Puntos: {mayor_puntaje}"

        mensaje.config(text=texto_final, fg=VERDE_EXITO)
        puntos_label.config(text=f"Puntos totales: {puntos}")

        mostrar_explicacion(
            "¡Juego terminado!",
            f"Terminaste todas las preguntas.\n\nPuntaje total: {puntos}\n\n{texto_final}"
        )

        girando_tema = False
        boton_tema.config(state="disabled")
        boton_pregunta.config(state="disabled")
        return

    tema_actual = random.choice(disponibles)
    resultado_tema.config(text=tema_actual)

    mostrar_explicacion(
        f"Tema: {tema_actual}",
        "¡Tema seleccionado!\n\nPresioná GIRAR PREGUNTA para comenzar.\n\nTambién podrás pedir una pista antes de responder."
    )

    girando_tema = False
    boton_tema.config(state="normal")
    boton_pregunta.config(state="normal")

def girar_ruleta_pregunta():
    global girando_pregunta
    if girando_pregunta or girando_tema:
        return

    if tema_actual is None:
        mensaje.config(text="Primero girá la ruleta de temas.", fg=ROJO_ERROR)
        return

    disponibles = [
        item for item in preguntas[tema_actual]
        if item not in preguntas_usadas[tema_actual]
    ]

    if not disponibles:
        mensaje.config(text="Ya respondiste todas las preguntas de este tema.", fg=ROJO_ERROR)
        boton_pregunta.config(state="disabled")
        return

    girando_pregunta = True
    boton_tema.config(state="disabled")
    boton_pregunta.config(state="disabled")

    resultado_pregunta.config(text="GIRANDO...")
    mostrar_explicacion(
        "Preparando pregunta",
        "La ruleta está eligiendo una pregunta.\n\n¡Leé con atención y usá la pista si la necesitás!"
    )
    animar_ruleta_pregunta(0)

def animar_ruleta_pregunta(contador):
    global pregunta_actual, girando_pregunta

    disponibles = [
        item for item in preguntas[tema_actual]
        if item not in preguntas_usadas[tema_actual]
    ]

    if not disponibles:
        girando_pregunta = False
        boton_tema.config(state="normal")
        boton_pregunta.config(state="disabled")
        return

    if contador < 20:
        temporal = random.choice(disponibles)
        resultado_pregunta.config(text=temporal["pregunta"])
        ventana.after(60 + contador * 5, lambda: animar_ruleta_pregunta(contador + 1))
        return

    pregunta_actual = random.choice(disponibles)
    preguntas_usadas[tema_actual].append(pregunta_actual)

    resultado_pregunta.config(text="¡PREGUNTA ELEGIDA!")
    mostrar_pregunta()

    girando_pregunta = False
    boton_tema.config(state="normal")
    boton_pregunta.config(state="normal")

def mostrar_pregunta():
    pregunta.config(text=pregunta_actual["pregunta"])

    opciones = pregunta_actual["opciones"].copy()
    random.shuffle(opciones)

    for i, boton in enumerate(botones):
        boton.config(
            text=opciones[i],
            state="normal",
            bg=COLORES_RESPUESTAS[i],
            fg=TEXTO_PRINCIPAL,
            activebackground=LAVANDA_PASTEL
        )

    boton_pista.config(state="normal")
    mensaje.config(text="Leé la pregunta y elegí una respuesta.", fg=TEXTO_SUAVE)

    mostrar_explicacion(
        "¡Tu turno!",
        "Leé la pregunta de la izquierda y elegí una opción.\n\nDespués de responder, acá aparecerá la explicación."
    )

def mostrar_pista():
    if pregunta_actual is None:
        mostrar_explicacion("Todavía no hay pregunta", "Primero girá la ruleta de temas y después la de preguntas.")
        return

    if all(boton["state"] == "disabled" for boton in botones):
        return

    mostrar_explicacion(
        "PISTA PARA RESOLVER",
        pregunta_actual.get("pista", "Identificá la respuesta y descartá las opciones que describen otro tema.")
    )
    mensaje.config(text="Pista consultada. ¡Ahora elegí tu respuesta!", fg=TEXTO_SUAVE)

def comprobar(respuesta):
    global puntos
    if pregunta_actual is None:
        return

    if all(boton["state"] == "disabled" for boton in botones):
        return

    correcta = pregunta_actual["respuesta"]
    explicaciones = pregunta_actual["explicacion"]

    for boton in botones:
        boton.config(state="disabled")

    boton_pista.config(state="disabled")

    if respuesta == correcta:
        puntos += 1
        puntos_por_tema[tema_actual] += 1
        mensaje.config(text=f"¡CORRECTO! +1 punto | Puntos: {puntos}", fg=VERDE_EXITO)
        
        texto = (
            f"¡Respuesta correcta!\n\n"
            f"Tu respuesta:\n{respuesta}\n\n"
            f"¿Por qué es correcta?\n{explicaciones['correcta']}\n\n"
            f"Ganaste 1 punto."
        )
        mostrar_explicacion("¡Excelente!", texto)
    else:
        motivo = explicaciones["incorrectas"].get(respuesta, "Esta opción no es una respuesta correcta.")
        mensaje.config(text=f"Incorrecto. La respuesta era: {correcta} | Puntos: {puntos}", fg=ROJO_ERROR)

        texto = (
            f"Respuesta incorrecta\n\n"
            f"Tu respuesta:\n{respuesta}\n\n"
            f"¿Por qué no es correcta?\n{motivo}\n\n"
            f"Respuesta correcta:\n{correcta}\n\n"
            f"¿Por qué es correcta?\n{explicaciones['correcta']}\n"
        )
        mostrar_explicacion("📖 ¡Vamos a aprender!", texto)

    for boton in botones:
        if boton["text"] == correcta:
            boton.config(bg=VERDE_EXITOO, fg=TEXTO_PRINCIPAL)
        elif boton["text"] == respuesta and respuesta != correcta:
            boton.config(bg=ROJO_ERRORR, fg=TEXTO_PRINCIPAL)

    puntos_label.config(text=f"Puntos: {puntos}")

def reiniciar_juego():
    global puntos, tema_actual, pregunta_actual
    global girando_tema, girando_pregunta
    global preguntas_usadas, puntos_por_tema

    puntos = 0
    tema_actual = None
    pregunta_actual = None
    girando_tema = False
    girando_pregunta = False

    preguntas_usadas = {tema: [] for tema in temas}
    puntos_por_tema = {tema: 0 for tema in temas}

    resultado_tema.config(text="GIRAR TEMA")
    resultado_pregunta.config(text="GIRAR PREGUNTA")
    pregunta.config(text="Tocá primero el botón de temas")

    mensaje.config(text="", fg=TEXTO_SUAVE)
    puntos_label.config(text="Puntos: 0")

    for i, boton in enumerate(botones):
        boton.config(
            text="",
            state="disabled",
            bg=COLORES_RESPUESTAS[i],
            fg=TEXTO_PRINCIPAL
        )

    boton_tema.config(state="normal")
    boton_pregunta.config(state="disabled")
    boton_pista.config(state="disabled")

    mostrar_explicacion(
        "¡Juego reiniciado!",
        "Empezá girando la ruleta de temas.\n\nPodes pedir una pista.\n\nLas respuestas correctas suman un punto."
    )

ventana = tk.Tk()
ventana.title("Preguntados de Programación")
ventana.geometry("1250x700")
ventana.minsize(1050, 700)
ventana.config(bg=FONDO_PRINCIPAL)

titulo = tk.Label(
    ventana,
    text="PREGUNTADOS DE PROGRAMACIÓN",
    font=("Arial", 22, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=FONDO_PRINCIPAL
)
titulo.pack(pady=(15, 2))

subtitulo = tk.Label(
    ventana,
    text="Girá, pensá, respondé y aprendé con nosotros.",
    font=("Arial", 12),
    fg=TEXTO_SUAVE,
    bg=FONDO_PRINCIPAL
)
subtitulo.pack(pady=3)

contenedor_principal = tk.Frame(ventana, bg=FONDO_PRINCIPAL)
contenedor_principal.pack(fill="both", expand=True, padx=16, pady=8)

frame_juego = tk.Frame(contenedor_principal, bg=FONDO_PRINCIPAL)
frame_juego.pack(side="left", fill="both", expand=True, padx=(0, 8))

frame_ruletas = tk.Frame(frame_juego, bg=FONDO_PRINCIPAL)
frame_ruletas.pack(pady=8)

frame_tema = tk.Frame(
    frame_ruletas,
    bg=COLOR_CARD,
    padx=16,
    pady=12,
    highlightbackground=ROSA_PASTEL,
    highlightthickness=2
)
frame_tema.grid(row=0, column=0, padx=8, sticky="nsew")

tk.Label(
    frame_tema,
    text="RULETA DE TEMAS",
    font=("Arial", 14, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=COLOR_CARD
).pack(pady=4)

resultado_tema = tk.Label(
    frame_tema,
    text="",
    font=("Arial", 13, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=AMARILLO_PASTEL,
    width=19,
    height=2,
    wraplength=160,
    relief="flat"
)
resultado_tema.pack(pady=5)

boton_tema = tk.Button(
    frame_tema,
    text="GIRAR TEMA",
    font=("Arial", 12, "bold"),
    bg=NARANJA_PASTEL,
    fg=TEXTO_PRINCIPAL,
    activebackground=ROJO_PASTEL,
    padx=12,
    pady=6,
    relief="flat",
    cursor="hand2",
    command=girar_ruleta_tema
)
boton_tema.pack(pady=4)

frame_pregunta_ruleta = tk.Frame(
    frame_ruletas,
    bg=COLOR_CARD,
    padx=16,
    pady=12,
    highlightbackground=LAVANDA_PASTEL,
    highlightthickness=2
)
frame_pregunta_ruleta.grid(row=0, column=1, padx=8, sticky="nsew")

tk.Label(
    frame_pregunta_ruleta,
    text="RULETA DE PREGUNTAS",
    font=("Arial", 14, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=COLOR_CARD
).pack(pady=4)

resultado_pregunta = tk.Label(
    frame_pregunta_ruleta,
    text="",
    font=("Arial", 12, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=CELESTE_PASTEL,
    width=25,
    height=2,
    wraplength=220,
    relief="flat"
)
resultado_pregunta.pack(pady=5)

boton_pregunta = tk.Button(
    frame_pregunta_ruleta,
    text="GIRAR PREGUNTA",
    font=("Arial", 12, "bold"),
    bg=LAVANDA_PASTEL,
    fg=TEXTO_PRINCIPAL,
    activebackground=CELESTE_PASTEL,
    padx=10,
    pady=6,
    state="disabled",
    relief="flat",
    cursor="hand2",
    command=girar_ruleta_pregunta
)
boton_pregunta.pack(pady=4)

pregunta = tk.Label(
    frame_juego,
    text="Tocá primero el botón de temas",
    font=("Arial", 12, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=COLOR_CARD,
    wraplength=620,
    justify="center",
    padx=14,
    pady=14,
    relief="flat",
    highlightbackground=VERDE_PASTEL,
    highlightthickness=2
)
pregunta.pack(pady=10, padx=5, fill="x")

frame_respuestas = tk.Frame(frame_juego, bg=FONDO_PRINCIPAL)
frame_respuestas.pack(pady=3, fill="x")

botones = []
for i in range(4):
    boton = tk.Button(
        frame_respuestas,
        text="",
        font=("Arial", 11, "bold"),
        bg=COLORES_RESPUESTAS[i],
        fg=TEXTO_PRINCIPAL,
        activebackground=LAVANDA_PASTEL,
        activeforeground=TEXTO_PRINCIPAL,
        wraplength=600,
        justify="center",
        pady=8,
        state="disabled",
        relief="flat",
        cursor="hand2",
        command=lambda i=i: comprobar(botones[i]["text"])
    )
    boton.pack(pady=4, padx=5, fill="x")
    botones.append(boton)

boton_pista = tk.Button(
    frame_juego,
    text="PISTA",
    font=("Arial", 11, "bold"),
    bg=AMARILLO_PASTEL,
    fg=TEXTO_PRINCIPAL,
    activebackground=NARANJA_PASTEL,
    padx=18, 
    pady=6,
    state="disabled",
    relief="flat",
    cursor="hand2",
    command=mostrar_pista
)
boton_pista.pack(pady=8)

mensaje = tk.Label(
    frame_juego,
    text="",
    font=("Arial", 10, "bold"),
    bg=FONDO_PRINCIPAL,
    fg=TEXTO_SUAVE,
    wraplength=650
)
mensaje.pack(pady=4)

puntos_label = tk.Label(
    frame_juego,
    text="Puntos: 0",
    font=("Arial", 12, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=FONDO_PRINCIPAL
)
puntos_label.pack(pady=3)

boton_reiniciar = tk.Button(
    frame_juego,
    text="REINICIAR JUEGO",
    font=("Arial", 10, "bold"),
    bg=ROSA_PASTEL,
    fg=TEXTO_PRINCIPAL,
    activebackground=NARANJA_PASTEL,
    padx=15,
    pady=6,
    relief="flat",
    cursor="hand2",
    command=reiniciar_juego
)
boton_reiniciar.pack(pady=6)

tk.Label(
    frame_juego,
    text="Curso: 6TO 2DA",
    font=("Arial", 9, "italic"),
    fg=TEXTO_SUAVE,
    bg=FONDO_PRINCIPAL
).pack(pady=2)

frame_explicacion = tk.Frame(
    contenedor_principal,
    bg=COLOR_CARD,
    width=380,
    highlightbackground=LAVANDA_PASTEL,
    highlightthickness=2
)
frame_explicacion.pack(side="right", fill="both", expand=False)
frame_explicacion.pack_propagate(False)

tk.Label(
    frame_explicacion,
    text="EXPLICACIÓN DE RESPUESTAS",
    font=("Arial", 13, "bold"),
    fg=TEXTO_PRINCIPAL,
    bg=LAVANDA_PASTEL,
    pady=14,
    wraplength=350
).pack(fill="x")

cuadro_titulo = tk.Label(
    frame_explicacion,
    text="Verifica tu respuesta",
    font=("Arial", 12, "bold"),
    fg=VERDE_EXITO,
    bg=COLOR_CARD,
    wraplength=340,
    justify="left",
    anchor="w",
    padx=14,
    pady=12
)
cuadro_titulo.pack(fill="x")

tk.Frame(frame_explicacion, bg=NARANJA_PASTEL, height=3).pack(fill="x", padx=14, pady=2)

frame_texto = tk.Frame(frame_explicacion, bg=COLOR_CARD)
frame_texto.pack(fill="both", expand=True, padx=10, pady=8)

cuadro_contenido = tk.Text(
    frame_texto,
    font=("Arial", 12),
    fg=TEXTO_PRINCIPAL,
    bg=COLOR_CARD,
    wrap="word",
    relief="flat",
    padx=10,
    pady=8,
)
cuadro_contenido.pack(side="left", fill="both", expand=True)

mostrar_explicacion(
    "¡Hola!",
    "Acá podes verificar tu respuesta:\n\n"
    "1. Si es correcta.\n\n"
    "2. Si es incorrecta.\n\n"
    "3. Si necesitás ayuda, usa la pista.\n\n"
    "4. Elegi la opción que te parezca y espera.\n\n"
    "5. Lee la explicación para entender por qué es correcta o no.\n\n"
    "Cada respuesta correcta suma un punto."
)

ventana.mainloop()