from pathlib import Path


def listar_archivos():
    carpeta = Path("archivos")

    print("Leyendo archivos...\n")

    for archivo in carpeta.iterdir():
        if archivo.suffix == ".pdf":
            print("PDF encontrado:", archivo.name)

def main():
    print("Iniciando organizador de PDFs")
    listar_archivos()
    from pathlib import Path

def crear_carpeta():
    carpeta = Path("HUEHUETOCA")
    carpeta.mkdir(exist_ok=True)
    print("Carpeta creada o ya existente")


crear_carpeta()


if __name__ == "__main__":
    main()