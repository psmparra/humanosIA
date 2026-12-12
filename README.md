# humanosIA

Editor académico local para español latinoamericano. Abre **index.html** en un navegador moderno. Puedes descargar el repositorio con Code → Download ZIP y extraerlo antes de abrirlo. Funciona sin servidor, claves ni conexión a internet.

## Cómo revisar un documento

1. Arrastra un archivo .docx o pega el texto y pulsa **Mejorar texto**. Los documentos Word se revisan al abrirlos.
2. Selecciona cualquier expresión resaltada para editarla o recuperar el original. **Ver original** permite comparar las versiones.
3. Pulsa **Descargar .docx** para guardar la revisión antes de cerrar la pestaña. Se descarga la versión revisada incluso si estás mirando el original.

## Alcance

El editor usa reglas de sustitución, sin un modelo generativo. Revisa el sentido de cada propuesta y las citas antes de entregar el trabajo. No estima la autoría ni garantiza resultados en detectores.

La vista muestra texto sin maquetación. En documentos Word se modifica el XML del cuerpo, incluidas las tablas. Se omiten párrafos con estructuras complejas como campos, vínculos y revisiones, y se deja intacto el contenido a partir de un encabezado independiente de referencias o bibliografía. Los encabezados de página y las notas se conservan sin revisar. El formato de expresiones repartidas entre varios estilos puede variar. Guarda una copia del original.

## Desarrollo

El archivo index.html es autónomo. Incluye JSZip con licencia MIT, disponible en JSZip-LICENSE.md. Las reglas de español se encuentran en la constante rules y su ampliación mediante Object.assign.

Para ejecutar las pruebas en Linux con Chromium en /usr/bin/chromium, instala python-docx y playwright en un entorno virtual y ejecuta python test_word.py desde la raíz del proyecto. Se generan documentos temporales para comprobar la importación, revisión y descarga.
