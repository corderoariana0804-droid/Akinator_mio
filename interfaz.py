import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

from arbol import ArbolDecision
from archivos import GestorArchivos

# Clase principal de la interfaz gráfica.
class AplicacionGUI(tk.Tk): ##crea una ventana usando Tkinder

    # Constructor de la ventana.
    # E: ninguna.
    # S: crea la ventana principal del juego.
    # R: requiere tener Tkinter disponible.
    def __init__(self):

        super().__init__() #activa la ventana base

        self.title('Adivina en qué estoy pensando')
        self.geometry('760x520')
        self.resizable(False, False)
        self.configure(bg='#2b2b2b')

        self.gestor = GestorArchivos()
        self.ruta_actual = self.gestor.ruta_por_defecto

        try:
            self.arbol = self.gestor.cargar_arbol(self.ruta_actual)
        except Exception:
            self.arbol = ArbolDecision()

        self.nodo_actual = None

        self.frame_actual = None

        self.mostrar_pantalla_inicial()
        
            # Limpia la ventana antes de mostrar otra pantalla.
    # E: ninguna.
    # S: elimina el frame anterior y crea uno nuevo.
    # R: ninguna.
    def limpiar_ventana(self):

        if self.frame_actual is not None:
            self.frame_actual.destroy()

        self.frame_actual = tk.Frame(self, bg='#2b2b2b')
        self.frame_actual.pack(fill='both', expand=True)

    # Crea botones con el mismo estilo.
    # E: texto del botón y función que se ejecutará.
    # S: botón configurado.
    # R: comando debe ser una función.
    def crear_boton(self, texto, comando):

        boton = tk.Button(
            self.frame_actual,
            text=texto,
            command=comando,
            font=('Arial', 12, 'bold'),
            bg='#d9c7a2',
            fg='#2b2b2b',
            width=24
        )

        return boton
    
    # Muestra la pantalla inicial del juego.
    # E: ninguna.
    # S: pantalla con instrucciones y botones principales.
    # R: ninguna.
    def mostrar_pantalla_inicial(self):

        self.limpiar_ventana()

        titulo = tk.Label(
            self.frame_actual,
            text='Adivina en qué estoy pensando',
            font=('Arial', 22, 'bold'),
            bg='#2b2b2b',
            fg='#d9c7a2'
        )

        titulo.pack(pady=25)

        instrucciones = tk.Label(
            self.frame_actual,
            text='Piensa en un elemento.\nEl sistema intentará adivinarlo usando preguntas de Sí o No.',
            font=('Arial', 12),
            bg='#2b2b2b',
            fg='white',
            justify='center'
        )

        instrucciones.pack(pady=10)

        self.crear_boton(
            'Iniciar partida',
            self.iniciar_partida
        ).pack(pady=10)

        self.crear_boton(
            'Cargar árbol',
            self.cargar_arbol_desde_archivo
        ).pack(pady=10)

        self.crear_boton(
            'Guardar árbol',
            self.guardar_arbol_manual
        ).pack(pady=10)

        self.crear_boton(
            'Salir',
            self.destroy
        ).pack(pady=10)

        ruta = tk.Label(
            self.frame_actual,
            text='Archivo actual: ' + self.ruta_actual,
            font=('Arial', 10),
            bg='#2b2b2b',
            fg='#bfbfbf'
        )

        ruta.pack(pady=20)
        
    # Inicia una partida desde la raíz del árbol.
    # E: ninguna.
    # S: coloca el nodo actual en la raíz y muestra la primera pregunta.
    # R: el árbol debe tener una raíz.
    def iniciar_partida(self): #inicia el juego desde la raiz

        self.nodo_actual = self.arbol.obtener_raiz() #pone al jugador en la primera pregunta
        
        self.mostrar_nodo_actual()

    # Muestra el nodo actual en pantalla.
    # Si es pregunta, muestra botones Sí y No.
    # Si es respuesta, intenta adivinar.
    # E: ninguna.
    # S: pantalla actualizada según el nodo.
    # R: nodo_actual no debe ser None.
    def mostrar_nodo_actual(self): #revisa que tipo de nodo se esta viendo

        self.limpiar_ventana()

        if self.nodo_actual.es_pregunta(): 

            texto = tk.Label(
                self.frame_actual,
                text=self.nodo_actual.texto,
                font=('Arial', 18, 'bold'),
                bg='#2b2b2b',
                fg='#d9c7a2',
                wraplength=680,
                justify='center'
            )

            texto.pack(pady=70)

            self.crear_boton(
                'Sí',
                self.responder_si
            ).pack(pady=10)

            self.crear_boton(
                'No',
                self.responder_no
            ).pack(pady=10)

            self.crear_boton(
                'Volver al inicio',
                self.mostrar_pantalla_inicial
            ).pack(pady=25)

        else:

            texto = tk.Label(
                self.frame_actual,
                text='¿Estabas pensando en ' + self.nodo_actual.texto + '?',
                font=('Arial', 18, 'bold'),
                bg='#2b2b2b',
                fg='#d9c7a2',
                wraplength=680,
                justify='center'
            )

            texto.pack(pady=70)

            self.crear_boton(
                'Sí, adivinaste',
                self.adivino_correctamente
            ).pack(pady=10)

            self.crear_boton(
                'No, te enseño',
                self.iniciar_aprendizaje
            ).pack(pady=10)

            self.crear_boton(
                'Volver al inicio',
                self.mostrar_pantalla_inicial
            ).pack(pady=25)
            
    # Procesa la respuesta Sí del usuario.
    # E: clic en el botón Sí.
    # S: avanza hacia el hijo sí del nodo actual.
    # R: el nodo actual debe ser una pregunta.
    def responder_si(self):

        self.nodo_actual = self.nodo_actual.hijo_si #respuesta si, nos vamos por la rama del si
        
        self.mostrar_nodo_actual()

    # Procesa la respuesta No del usuario.
    # E: clic en el botón No.
    # S: avanza hacia el hijo no del nodo actual.
    # R: el nodo actual debe ser una pregunta.
    def responder_no(self):

        self.nodo_actual = self.nodo_actual.hijo_no #respuesta no, nos vamos por la rama del no
        self.mostrar_nodo_actual()

    # Se ejecuta cuando el sistema adivina correctamente.
    # E: clic en Sí, adivinaste.
    # S: muestra mensaje de victoria.
    # R: ninguna.
    def adivino_correctamente(self):

        messagebox.showinfo(
            'Resultado',
            '¡Gané! Logré adivinar lo que pensabas.'
        )

        self.mostrar_pantalla_final()
        
    # Muestra la pantalla final después de ganar o aprender.
    # E: ninguna.
    # S: pantalla con opciones para jugar otra vez, volver al inicio o salir.
    # R: ninguna.
    def mostrar_pantalla_final(self):

        self.limpiar_ventana()

        mensaje = tk.Label(
            self.frame_actual,
            text='¿Quieres jugar otra partida?',
            font=('Arial', 20, 'bold'),
            bg='#2b2b2b',
            fg='#d9c7a2'
        )

        mensaje.pack(pady=90)

        self.crear_boton(
            'Nueva partida',
            self.iniciar_partida
        ).pack(pady=10)

        self.crear_boton(
            'Pantalla inicial',
            self.mostrar_pantalla_inicial
        ).pack(pady=10)

        self.crear_boton(
            'Salir',
            self.destroy
        ).pack(pady=10)
        
    # Inicia el proceso de aprendizaje cuando el sistema falla.
    # E: clic en el botón No, te enseño.
    # S: muestra formulario para agregar respuesta correcta y pregunta nueva.
    # R: nodo_actual debe ser una respuesta incorrecta.
    def iniciar_aprendizaje(self):

        respuesta_incorrecta = self.nodo_actual.texto

        self.limpiar_ventana()

        titulo = tk.Label(
            self.frame_actual,
            text='Ayúdame a aprender',
            font=('Arial', 20, 'bold'),
            bg='#2b2b2b',
            fg='#d9c7a2'
        )

        titulo.pack(pady=20)

        info = tk.Label(
            self.frame_actual,
            text='Yo pensé que era: ' + respuesta_incorrecta,
            font=('Arial', 12),
            bg='#2b2b2b',
            fg='white'
        )

        info.pack(pady=5)

        tk.Label(
            self.frame_actual,
            text='¿Cuál era la respuesta correcta?',
            font=('Arial', 11, 'bold'),
            bg='#2b2b2b',
            fg='white'
        ).pack(pady=5)

        entrada_respuesta = tk.Entry(
            self.frame_actual,
            font=('Arial', 12),
            width=48
        )

        entrada_respuesta.pack(pady=5)

        tk.Label(
            self.frame_actual,
            text='Escribe una pregunta que diferencie ambas respuestas:',
            font=('Arial', 11, 'bold'),
            bg='#2b2b2b',
            fg='white'
        ).pack(pady=5)

        entrada_pregunta = tk.Entry(
            self.frame_actual,
            font=('Arial', 12),
            width=60
        )

        entrada_pregunta.pack(pady=5)

        tk.Label(
            self.frame_actual,
            text='Para la nueva respuesta, la respuesta a esa pregunta sería:',
            font=('Arial', 11, 'bold'),
            bg='#2b2b2b',
            fg='white'
        ).pack(pady=5)

        opcion = tk.StringVar(value='')

        opciones_frame = tk.Frame(
            self.frame_actual,
            bg='#2b2b2b'
        )

        opciones_frame.pack(pady=5)

        tk.Radiobutton(
            opciones_frame,
            text='Sí',
            variable=opcion,
            value='si',
            font=('Arial', 11),
            bg='#2b2b2b',
            fg='white',
            selectcolor='#2b2b2b'
        ).pack(side='left', padx=20)

        tk.Radiobutton(
            opciones_frame,
            text='No',
            variable=opcion,
            value='no',
            font=('Arial', 11),
            bg='#2b2b2b',
            fg='white',
            selectcolor='#2b2b2b'
        ).pack(side='left', padx=20)

        boton_guardar = tk.Button(
            self.frame_actual,
            text='Guardar aprendizaje',
            command=lambda: self.guardar_aprendizaje(
                entrada_respuesta.get(),
                entrada_pregunta.get(),
                opcion.get()
            ),
            font=('Arial', 12, 'bold'),
            bg='#d9c7a2',
            fg='#2b2b2b',
            width=24
        )

        boton_guardar.pack(pady=20)

        self.crear_boton(
            'Cancelar',
            self.mostrar_pantalla_inicial
        ).pack(pady=5)
        
    # Guarda el nuevo aprendizaje dentro del árbol.
    # E: respuesta correcta, pregunta nueva y opción sí/no.
    # S: árbol actualizado y guardado automáticamente.
    # R: ningún campo puede estar vacío.
    def guardar_aprendizaje(self, respuesta_correcta, pregunta_nueva, opcion):

        respuesta_correcta = respuesta_correcta.strip()
        pregunta_nueva = pregunta_nueva.strip()

        if respuesta_correcta == '': #valida que no esten vacios
            messagebox.showerror(
                'Error',
                'La respuesta correcta no puede estar vacía.'
            )
            return

        if pregunta_nueva == '':
            messagebox.showerror(
                'Error',
                'La nueva pregunta no puede estar vacía.'
            )
            return

        if opcion not in ['si', 'no']: #valida que haya elegido si o no
            messagebox.showerror(
                'Error',
                'Debes indicar si para la nueva respuesta sería Sí o No.'
            )
            return

        if not pregunta_nueva.endswith('?'):
            pregunta_nueva += '?'

        try:
            self.arbol.aprender(
                self.nodo_actual,
                respuesta_correcta,
                pregunta_nueva,
                opcion
            )

            self.gestor.guardar_arbol(
                self.arbol,
                self.ruta_actual
            )

            messagebox.showinfo(
                'Aprendizaje guardado',
                'Listo, aprendí algo nuevo y guardé el árbol automáticamente.'
            )

            self.mostrar_pantalla_final()

        except Exception as error:
            messagebox.showerror(
                'Error',
                'No se pudo guardar el aprendizaje: ' + str(error)
            )
            
        # Permite cargar un árbol desde un archivo seleccionado.
    # E: archivo JSON seleccionado por el usuario.
    # S: árbol cargado o árbol por defecto si ocurre un error.
    # R: el archivo debe existir, poder leerse y tener formato correcto.
    def cargar_arbol_desde_archivo(self):

        ruta = filedialog.askopenfilename(
        title='Seleccionar árbol',
        initialdir='datos/ejemplos',
        filetypes=[
            ('Archivos JSON', '*.json'),
            ('Todos los archivos', '*.*')
        ]
    )

        if ruta == '':
            return

        try:
            self.arbol = self.gestor.cargar_arbol(ruta)
            self.ruta_actual = ruta

            messagebox.showinfo(
                'Árbol cargado',
                'El árbol se cargó correctamente.'
            )

            self.mostrar_pantalla_inicial()

        except Exception as error:
            messagebox.showerror(
                'Error al cargar',
                'No se pudo cargar el archivo. Se usará el árbol por defecto.\n\nDetalle: ' + str(error)
            )

            self.arbol = ArbolDecision()
            self.ruta_actual = self.gestor.ruta_por_defecto
            self.mostrar_pantalla_inicial()

    # Permite guardar manualmente el árbol actual.
    # E: ruta seleccionada por el usuario.
    # S: archivo JSON guardado.
    # R: debe poder escribirse en la ubicación seleccionada.
    def guardar_arbol_manual(self):

        ruta = filedialog.asksaveasfilename(
            title='Guardar árbol',
            defaultextension='.json',
            filetypes=[
                ('Archivos JSON', '*.json')
            ]
        )

        if ruta == '':
            return

        try:
            self.gestor.guardar_arbol(
                self.arbol,
                ruta
            )

            self.ruta_actual = ruta

            messagebox.showinfo(
                'Guardado',
                'El árbol se guardó correctamente.'
            )

            self.mostrar_pantalla_inicial()

        except Exception as error:
            messagebox.showerror(
                'Error al guardar',
                'No se pudo guardar el archivo: ' + str(error)
            )