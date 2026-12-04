## ---------------------------------------------------------------------
## Monika's Library
##
## Piezas:
##   0) header del submod
##   1) persistent propio       -> recuerda qué libros se han leído
##   2) registro de libros      -> equivalente a TYPE_NORMAL + addEvent de las historias
##   3) pantalla (screen)       -> la interfaz con la lista de libros
##   4) entrada del menú        -> el botón en Hey, Monika -> Literatura
##   5) labels                  -> menú, lectura y cada libro
## ---------------------------------------------------------------------

init -990 python in mas_submod_utils:
    Submod(
        author="Inad",
        name="Monikas Library",
        description="Una biblioteca propia donde Monika lee libros desde una interfaz personalizada.",
        version="1.0.0"
    )


## 1) PERSISTENT PROPIO (prefijo único para no chocar con MAS ni otros submods)
default persistent._mis_libros_leidos = {}


## 2) REGISTRO DE LIBROS
##    Se define en init -10 para que exista antes de añadir libros.
init -10 python in mis_libros:

    ## Tipos de libro (como TYPE_NORMAL / TYPE_SCARY en las historias)
    TYPE_NOVELA = "novela"
    TYPE_CUENTO = "cuento"
    TYPE_POEMA = "poema"

    ## id -> datos del libro
    CATALOGO = {}

    def add_libro(libro_id, titulo, autor, tipo, label):
        """
        Registra un libro.
        libro_id : texto único (usa un prefijo propio)
        titulo   : título que se verá en la lista
        autor    : autor que se verá en la lista
        tipo     : TYPE_NOVELA, TYPE_CUENTO o TYPE_POEMA
        label    : nombre del label que contiene el diálogo del libro
        """
        if libro_id in CATALOGO:
            raise Exception("mis_libros: id duplicado: " + libro_id)
        CATALOGO[libro_id] = {
            "titulo": titulo,
            "autor": autor,
            "tipo": tipo,
            "label": label,
        }

    def lista_para_menu(tipo=None):
        """
        Devuelve [(id, titulo, autor, leido)] ordenado por título.
        Si se pasa un tipo, filtra solo ese tipo.
        (Los diccionarios de Python 2 no tienen orden, por eso se ordena aquí.)
        """
        leidos = renpy.store.persistent._mis_libros_leidos
        items = []
        for libro_id, libro in CATALOGO.items():
            if tipo is None or libro["tipo"] == tipo:
                items.append((
                    libro_id,
                    libro["titulo"],
                    libro["autor"],
                    leidos.get(libro_id, 0) > 0
                ))
        items.sort(key=lambda x: x[1].lower())
        return items

    ## --- ESTILO DE LA INTERFAZ (cambia aquí colores y medidas) ---------
    BORDE_COLOR = "#DEB887"        # madera clara (también el de las líneas)
    BORDE_GROSOR = 4               # 2 px de partida + 2 px más ancho
    FONDO_COLOR = "#3B2A1E"        # fondo del panel (marrón oscuro)
    TEXTO_COLOR = "#F5E6CC"        # texto normal (crema)
    TEXTO_HOVER = "#DEB887"        # texto al pasar el ratón

    SEPARACION_LIBROS = 5          # distancia total entre un libro y el siguiente
    LINEA_GROSOR = 1               # grosor de la línea separadora
    LINEA_ARRIBA = (SEPARACION_LIBROS - LINEA_GROSOR) // 2
    LINEA_ABAJO = SEPARACION_LIBROS - LINEA_GROSOR - LINEA_ARRIBA
    MARGEN_SUPERIOR = 3            # distancia del primer libro al borde superior



## 3) PANTALLA (INTERFAZ)
##    Devuelve el id del libro elegido, o False si se pulsa "Volver".
##    Colores y medidas: ver "ESTILO DE LA INTERFAZ" (init -10, arriba).
screen mis_libros_ui(libros):
    modal True
    zorder 200

    ## Marco exterior = el borde de color madera clara
    frame:
        xalign 0.5
        yalign 0.5
        xsize 640
        ysize 520
        margin (0, 0)
        padding (mis_libros.BORDE_GROSOR, mis_libros.BORDE_GROSOR)
        background Solid(mis_libros.BORDE_COLOR)

        ## Marco interior = el panel
        frame:
            xfill True
            yfill True
            margin (0, 0)
            padding (20, 20)
            background Solid(mis_libros.FONDO_COLOR)

            vbox:
                spacing 12

                text "Biblioteca de Monika" size 28 xalign 0.5 color mis_libros.TEXTO_COLOR

                if libros:
                    viewport:
                        ysize 360
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vbox:
                            xfill True
                            spacing 0

                            ## El primer libro queda a 3 px del borde superior
                            null height mis_libros.MARGEN_SUPERIOR

                            for idx in range(len(libros)):
                                $ libro_id, titulo, autor, leido = libros[idx]

                                ## Entre libros: 5 px en total, con la línea en medio
                                if idx > 0:
                                    null height mis_libros.LINEA_ARRIBA
                                    frame:
                                        background Solid(mis_libros.BORDE_COLOR)
                                        xfill True
                                        ysize mis_libros.LINEA_GROSOR
                                        padding (0, 0)
                                        margin (0, 0)
                                    null height mis_libros.LINEA_ABAJO

                                hbox:
                                    spacing 10
                                    textbutton "[titulo] - [autor]":
                                        ypadding 0
                                        text_idle_color mis_libros.TEXTO_COLOR
                                        text_hover_color mis_libros.TEXTO_HOVER
                                        action Return(libro_id)
                                    if leido:
                                        text "(leído)" color mis_libros.TEXTO_HOVER
                else:
                    text "Todavía no hay libros en la biblioteca." color mis_libros.TEXTO_COLOR

                textbutton "Volver":
                    xalign 0.5
                    text_idle_color mis_libros.TEXTO_COLOR
                    text_hover_color mis_libros.TEXTO_HOVER
                    action Return(False)


## 4) ENTRADA EN EL MENÚ: Hey, Monika -> Literatura -> ¿Puedes leerme un libro?
##    IMPORTANTE: el valor de category debe ser EXACTAMENTE el mismo que usa
##    la entrada de las historias. Búscalo en script-stories.rpy de MAS
##    (aquí se asume "literature") y copia el suyo.
init 5 python:
    addEvent(
        Event(
            persistent.event_database,
            eventlabel="mis_libros_entrada",
            category=["literature"],
            prompt="¿Puedes leerme un libro?",
            pool=True,
            unlocked=True
        )
    )


## 5) LABELS
label mis_libros_entrada:
    m 1eua "¡Claro, [player]! Mira qué libros tengo en mi biblioteca."
    call mis_libros_menu
    m 1hua "Cuando quieras, volvemos a leer juntos."
    return


## Muestra la lista y lee el libro elegido; repite hasta pulsar "Volver".
label mis_libros_menu:
    $ mis_libros_lista = mis_libros.lista_para_menu()
    call screen mis_libros_ui(mis_libros_lista)
    $ mis_libros_elegido = _return

    if mis_libros_elegido:
        call mis_libros_leer(mis_libros_elegido)
        jump mis_libros_menu

    return


label mis_libros_leer(libro_id):
    $ mis_libros_actual = libro_id
    $ mis_libros_label = mis_libros.CATALOGO[libro_id]["label"]

    if renpy.has_label(mis_libros_label):
        call expression mis_libros_label
        $ persistent._mis_libros_leidos[mis_libros_actual] = persistent._mis_libros_leidos.get(mis_libros_actual, 0) + 1
    else:
        m 1ekc "Vaya, no encuentro ese libro en la estantería... algo salió mal."

    return


## ---------------------------------------------------------------------
## LIBROS
## Los libros ya NO van en este archivo: cada uno es un .rpy dentro de la
## carpeta Libros/. Ren'Py carga solo todos los .rpy del submod, así que
## basta con soltar un archivo nuevo allí; aquí no hay que editar nada.
## ---------------------------------------------------------------------

## REVISIÓN AL ARRANCAR (init 999: después de cargar todos los libros).
## Quita del catálogo los libros cuyo label no existe, para que nunca
## aparezcan en la lista ni den error al abrirlos.
init 999 python in mis_libros:
    for libro_id_ in list(CATALOGO.keys()):
        if not renpy.has_label(CATALOGO[libro_id_]["label"]):
            renpy.log(
                "mis_libros: se omite '" + libro_id_
                + "', no existe el label '" + CATALOGO[libro_id_]["label"] + "'"
            )
            del CATALOGO[libro_id_]
