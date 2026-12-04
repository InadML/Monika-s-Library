## ---------------------------------------------------------------------
## LIBRO: El faro olvidado
## Un libro = un archivo .rpy dentro de la carpeta Libros/.
## ---------------------------------------------------------------------

## 1) Registro en la biblioteca
init 5 python in mis_libros:
    add_libro(
        "mis_libros_faro",           # id único (usa prefijo propio)
        "El faro olvidado",          # título que se ve en la lista
        "Autor de ejemplo",          # autor que se ve en la lista
        TYPE_CUENTO,                 # TYPE_NOVELA, TYPE_CUENTO o TYPE_POEMA
        "mis_libros_faro"            # nombre del label de abajo
    )


## 2) Diálogo del libro (el label debe llamarse igual que el último
##    argumento de add_libro)
label mis_libros_faro:
    m 1eua "Había una vez un faro en una isla pequeña..."
    m 1eud "Su farero, un anciano llamado Tomás, encendía la luz cada noche."
    m 3hua "Y gracias a eso, ningún barco se perdió jamás."
    m 1eka "Fin."
    return
