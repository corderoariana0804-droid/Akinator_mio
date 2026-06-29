# Adivina en qué estoy pensando

Proyecto desarrollado en Python para el curso Taller de Programación.

La aplicación implementa un árbol binario de decisión interactivo capaz de realizar preguntas de Sí o No para intentar adivinar en qué está pensando el usuario. Cuando el sistema falla, aprende nuevas respuestas y preguntas, almacenándolas automáticamente en archivos para utilizarlas en futuras partidas.

## Características principales

* Programación Orientada a Objetos.
* Árbol binario de decisión.
* Interfaz gráfica desarrollada con Tkinter.
* Sistema de aprendizaje automático mediante preguntas.
* Carga y guardado de árboles desde archivos JSON.
* Guardado automático después de cada aprendizaje.
* Validación de errores y manejo de archivos dañados o vacíos.
* Posibilidad de jugar múltiples partidas sin cerrar la aplicación.

## Tecnologías utilizadas

* Python 3
* Tkinter
* JSON

## Estructura del proyecto

```txt
adivina_arbol_decision/
│
├── main.py
├── nodo.py
├── arbol.py
├── archivos.py
├── interfaz.py
│
├── datos/
│   └── arbol_guardado.json
│
├── ejemplos/
│   ├── animales.json
│   ├── comidas.json
│   ├── personajes.json
│   ├── objetos.json
│   └── lugares.json
│
└── docs/
    └── diseno_orientado_objetos.md
```

## Cómo ejecutar el proyecto

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Ejecutar el archivo principal:

```bash
python main.py
```

## Funcionamiento general

1. El usuario piensa en un elemento.
2. El sistema realiza preguntas de Sí o No.
3. Dependiendo de las respuestas, el árbol avanza por diferentes ramas.
4. Cuando llega a una hoja, intenta adivinar.
5. Si falla, el usuario enseña:

   * La respuesta correcta.
   * Una nueva pregunta diferenciadora.
   * Si para la nueva respuesta la contestación sería Sí o No.
6. El árbol se actualiza automáticamente y queda guardado para futuras ejecuciones.

## Requerimientos implementados

* Árbol binario de decisión.
* Interfaz gráfica funcional.
* Manejo de archivos.
* Aprendizaje automático.
* Validaciones de entrada.
* Separación entre lógica, interfaz y archivos.
* Persistencia de datos.
* Varias partidas sin cerrar la aplicación.

## Autor

Ariana Cordero Toruño

Curso: Taller de Programación
Instituto Tecnológico de Costa Rica

