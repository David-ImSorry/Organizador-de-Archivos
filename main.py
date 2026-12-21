import sys
# Esta cosa es para mover los archivos de un lugar a otro o algo así.
import shutil
# Esta cosa es para la implementación de la lectura de rutas o algo así.
from pathlib import Path

#Vamos a ubicar la carpeta donde está el ejecutables
#Este revisa si está congelado, es decir, si es ejecutable.
if getattr(sys, 'frozen', False):
     BASE_DIR = Path(sys.executable).resolve().parent
#Mientras que este revisa si es un script normal.
else:
     BASE_DIR = Path(__file__).resolve().parent

# Estas son las rutas de entrada y salida de archivos.
p = BASE_DIR / 'ArchivosVanAqui'
destino = BASE_DIR / 'ArchivosOrganizados'

# Esta cosa es para clasificar los sufijos de los archivos y ponerlos en una categoría. Es decir, DICCIONARIO.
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
# Por aquí se crean las carpetas de entrada y salida.
p.mkdir(parents=True, exist_ok=True)  # Esto vuelve a crear la carpeta 'ArchivosVanAqui' por si algún idiota se le ocurre borrarla (o si estas ejecutando esta cosa por primera vez)
destino.mkdir(parents=True, exist_ok=True)  # Crea la carpeta de salida 'ArchivosOrganizados'.

movidos = 0  # Contador de archivos movidos.

# Esto evita colisiones entre archivos, si un archivo tiene el mismo nombre, le añade un número para evitar sobreescritura, la numeracion es secuencial.
def resolver_colision(ruta_destino: Path) -> Path:
    if not ruta_destino.exists():
                return ruta_destino
    contador = 1
    while True:
        candidata = ruta_destino.with_name(f"{ruta_destino.stem}_{contador}{ruta_destino.suffix}")
        if not candidata.exists():
            return candidata
        contador += 1

# Esto revisa todo el contenido dentro de la ruta. El comando importante es "is_file".
for archivo in p.iterdir():    
    if archivo.is_file():
        sufijo = archivo.suffix.lower()  # Obtiene la extensión en minúsculas.
        categoria = reglas.get(sufijo, "Otros")  # Obtiene la categoría, si no existe categoría solo lo asigna como "Otros".
    
        carpeta_destino = destino / categoria  # Crea la ruta de destino para la categoría.
        carpeta_destino.mkdir(parents=True, exist_ok=True)  # Crea la carpeta de los destinos, es decir, CATEGORIAS.

        ruta_final = carpeta_destino / archivo.name  # Crea la ruta final para mover el archivo.
        if archivo.resolve() == ruta_final.resolve():  # Evita mover el archivo si ya está en la carpeta correcta.
            continue

        ruta_final = resolver_colision(ruta_final)

        # Esto mueve los archivos además de manejar errores.
        try:
            shutil.move(str(archivo), str(ruta_final))
            movidos += 1  # Incrementa el contador de archivos movidos.
        except (OSError, shutil.Error) as e:
            print(f"Error al mover el archivo {archivo.name}: {e}")

# Impresión de número de movimientos, solo para la terminal (TE JODES)
if movidos == 0:
    print("No se movió ningún archivo.")
else:
    print(f"Se movieron {movidos} archivos.")