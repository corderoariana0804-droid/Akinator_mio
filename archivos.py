import json
import os
from arbol import ArbolDecision

#Clase encargada del manejo de archivos
class GestorArchivos: #separa responsabilidades
    
    #Constructor del gestor de archivos
    #E: ruta del archivo por defecto
    #S: crea un gestor con una ruta predeterminada
    #R: -
    
    def __init__(self, ruta_por_defecto='datos/arbol_guardado.json'):
        self.ruta_por_defecto = ruta_por_defecto
        
    #Guarda el arbol en un archivo JSON
    #E: arbol de decision y ruta opcional
    #S: archivo JSON creado o actualizado
    #R: el arbol debe poder convertirse a diccionario
    
    def guardar_arbol(self, arbol, ruta=None): #recibe el arbol y lo guarda
        
        if ruta is None:
            ruta = self.ruta_por_defecto #si no se le pasa una ruta, usa la ruta por defecto
            
        carpeta = os.path.dirname(ruta) #obtiene la carpeta donde se va a guardar
        
        if carpeta !='':
            os.makedirs(carpeta, exist_ok=True)# crea la carpeta si no existe
            
        datos= arbol.convertir_a_diccionario() #convierte el arbol a diccionario
        
        with open(ruta, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4) #guarda el archivo en json con formato bonito
            
    #Carga el arbol desde un archivo JSON
    #E: ruta del archivo
    # S: árbol de decisión cargado.
    # R: el archivo debe existir, no estar vacío y tener formato correcto.
    def cargar_arbol(self, ruta):

        if not os.path.exists(ruta): #existe??
            raise FileNotFoundError('El archivo seleccionado no existe.')

        if os.path.getsize(ruta) == 0: #vacio??
            raise ValueError('El archivo está vacío.')

        with open(ruta, 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo) #carga json

        return ArbolDecision.crear_desde_diccionario(datos) #reconstruye el arbol