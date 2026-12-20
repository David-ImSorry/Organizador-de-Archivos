# Esta cosa es para la implementación de la lectura de rutas o algo así.
from pathlib import Path

# Esta es la ruta donde pones los archivos para que los organice.
p = Path('./ArchivosVanAqui')

# Esta cosa es para clasificar los sufijos de los archivos y ponerlos en
# una categoría. Es decir, DICCIONARIO.
reglas = {
    ".png"  :"Imagenes",
    ".jpg"  :"Imagenes",
    ".jpeg" :"Imagenes",

    ".mp4"  :"Videos",
    ".avi"  :"Videos",

    ".mp3"  :"Audios",
    ".wav"  :"Audios",
    ".ogg"  :"Audios",
}

# Esto revisa todo el contenido dentro de la ruta. El comando importante es "is_file".
for archivo in p.iterdir():
    if archivo.is_file():
        sufijo = archivo.suffix.lower()  # Obtiene la extensión en minúsculas.
        categoria = reglas.get(sufijo, "Otros")  # Obtiene la categoría o "Otros".
        print(archivo.name, "->", categoria)  # Imprime el nombre del archivo y su categoría.
