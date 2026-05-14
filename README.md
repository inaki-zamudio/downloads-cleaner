# downloads-cleaner
Script de Python para organizar automáticamente la carpeta de descargas por extensión y limpiar archivos antiguos mediante CLI.

## Uso
1. **Permisos de ejecución**:
   ```bash
    chmod +x file-sorter.py
   ```
2. **Comandos**:
    `./file-sorter.py -o`: Organiza archivos en distintos directorios
    `./file-sorter.py -c`: Limpieza interactiva de archivos antiguos
    `./file-sorter.py -oc`: Ejecuta ambas funciones

3. **Cómo editar tus directorios**:
   Busca la sección `extension_map` y ajusta las rutas según tu estructura deseada:
   ```python
    extension_map = {
    home / "MiCarpeta/Fotos": (".jpg", ".png"),
    home / "Documentos/PDFs": (".pdf"),
     }
   ```
4. **Si querés usarlo sin tener que escribir `./` cada vez**:

Mueve el archivo: `mv file-sorter.py ~/.local/bin/file-sorter`.
Ahora simplemente usa: `file-sorter -o`
