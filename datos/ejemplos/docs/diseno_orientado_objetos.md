# Documento de Diseño Orientado a Objetos

## Proyecto

Adivina en qué estoy pensando

## Descripción general

El proyecto consiste en una aplicación gráfica desarrollada en Python que utiliza un árbol binario de decisión para intentar adivinar un elemento pensado por el usuario mediante preguntas de Sí o No.

Cuando el sistema falla al adivinar, el usuario puede enseñarle una nueva respuesta y una nueva pregunta diferenciadora. El árbol se actualiza automáticamente y queda guardado en archivos JSON para mantener el aprendizaje entre ejecuciones.

---

# Clases utilizadas

## Clase NodoDecision

### Responsabilidad

Representar cada nodo del árbol binario.

### Atributos principales

* `texto`: almacena la pregunta o respuesta.
* `tipo_nodo`: indica si el nodo es pregunta o respuesta.
* `hijo_si`: referencia al nodo hijo de la respuesta Sí.
* `hijo_no`: referencia al nodo hijo de la respuesta No.

### Métodos principales

* `es_pregunta()`
* `es_respuesta()`
* `convertir_a_diccionario()`
* `crear_desde_diccionario()`

---

## Clase ArbolDecision

### Responsabilidad

Controlar toda la lógica del árbol de decisión.

### Atributos principales

* `raiz`: nodo principal del árbol.

### Métodos principales

* `crear_arbol_inicial()`
* `obtener_raiz()`
* `aprender()`
* `convertir_a_diccionario()`
* `crear_desde_diccionario()`

### Funcionamiento

La clase permite recorrer el árbol dependiendo de las respuestas del usuario y modificarlo cuando el sistema aprende una nueva respuesta.

---

## Clase GestorArchivos

### Responsabilidad

Guardar y cargar el árbol desde archivos JSON.

### Atributos principales

* `ruta_por_defecto`

### Métodos principales

* `guardar_arbol()`
* `cargar_arbol()`

### Funcionamiento

Convierte el árbol a diccionario y lo guarda en formato JSON. También reconstruye el árbol desde archivos previamente guardados.

---

## Clase AplicacionGUI

### Responsabilidad

Manejar toda la interfaz gráfica del sistema.

### Atributos principales

* `arbol`
* `gestor`
* `nodo_actual`
* `ruta_actual`
* `frame_actual`

### Métodos principales

* `mostrar_pantalla_inicial()`
* `iniciar_partida()`
* `mostrar_nodo_actual()`
* `responder_si()`
* `responder_no()`
* `iniciar_aprendizaje()`
* `guardar_aprendizaje()`
* `cargar_arbol_desde_archivo()`
* `guardar_arbol_manual()`

---

# Representación del árbol

El árbol se representa mediante nodos enlazados usando la clase `NodoDecision`.

Cada nodo de pregunta puede tener:

* un hijo para Sí
* un hijo para No

Las hojas del árbol representan respuestas finales.

---

# Recorrido del árbol

La aplicación inicia desde la raíz del árbol.

* Si el usuario responde Sí, se avanza al hijo Sí.
* Si responde No, se avanza al hijo No.

El recorrido continúa hasta llegar a una hoja.

---

# Aprendizaje

Cuando el sistema falla:

1. El usuario escribe la respuesta correcta.
2. El usuario agrega una nueva pregunta.
3. El usuario indica si para la nueva respuesta la contestación sería Sí o No.
4. El árbol reemplaza la respuesta incorrecta por una nueva pregunta con dos ramas.

---

# Manejo de archivos

El árbol se guarda en archivos JSON.

El programa:

* puede cargar árboles existentes
* guarda automáticamente después de aprender
* mantiene el aprendizaje entre ejecuciones

---

# Separación de responsabilidades

El proyecto separa:

* lógica del árbol
* interfaz gráfica
* manejo de archivos

Esto permite mantener el código más organizado y fácil de mantener.
