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

## Revisión con un informe externo

Después de revisar el documento, pega una frase de un párrafo del informe en el buscador. **Localizar** busca en el original y lleva al párrafo correspondiente en la vista activa. Pulsa otra vez para recorrer las coincidencias. El buscador ignora diferencias de mayúsculas y espacios. Usa la misma versión del documento que se analizó.

Las notas de lectura señalan párrafos repetidos, aperturas consecutivas similares y algunas afirmaciones que conviene contrastar con las fuentes. Solo aparecen en pantalla. Las reglas también reconocen ciertos preámbulos y omiten citas entre comillas que abarcan varios párrafos. Una comilla sin cerrar puede dejar el resto del texto sin revisar.

La aplicación no se conecta a Turnitin ni a Compilatio. Un informe de similitud y una estimación de escritura con IA miden cosas distintas. Sin mediciones comparables del mismo servicio no se puede afirmar que un indicador haya disminuido.

## Ritmo y precisión

En la revisión, **Escuchar** comienza desde la coincidencia localizada o el primer párrafo visible y continúa hasta que pulses **Detener**. Requiere una voz que el navegador identifique como local y en español. Se da preferencia a voces latinoamericanas.

Las notas sugieren revisar oraciones de unas 36 palabras o más, tres inicios iguales seguidos, cuatro oraciones de extensión similar y algunas expresiones vagas. Son orientaciones de lectura. Una repetición puede ser intencional y un término técnico puede ser preciso en su contexto.

**Editar párrafo** aparece junto a las notas en texto pegado y en párrafos simples de Word con un único nodo de texto. Al aplicar una edición manual, el párrafo queda marcado como un solo cambio. Comprueba los datos y las citas antes de exportar. Las notas no se incluyen en el archivo descargado.
