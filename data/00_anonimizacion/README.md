# Área privada de correspondencias

Esta carpeta está reservada para la tabla maestra que relaciona identificadores reales con claves sustitutas. Está excluida por `.gitignore` y no debe subirse, copiarse a notebooks ni incluirse en datasets publicables.

La carpeta se crea localmente para que el flujo pueda comprobar su existencia, pero sus archivos reales deben permanecer privados.

Ejemplo de archivo privado local (no crear aquí en el repositorio):

`tabla_maestra_id_estudiante.csv`

Columnas recomendadas privadas:

- `id_sustituto`
- `hash_identidad_normalizada` o referencia interna equivalente
- identificadores originales estrictamente necesarios para resolver coincidencias
- `fecha_creacion`

Los nombres, DNI y demás datos directos no deben salir de esta carpeta privada.
