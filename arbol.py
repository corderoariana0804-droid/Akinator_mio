from nodo import NodoDecision

#Clase que representa el arbol completo de decision
class ArbolDecision:
    
    #Constructor del arbol
    #E: reiz opcional
    #S: crea un arbol de decision
    #R: si no recibe raiz, crea un arbol inicial
    
    def __init__(self, raiz=None): #Crea el arbol
        if raiz is None:
            self.raiz=  self.crear_arbol_inicial()
        else:
            self.raiz = raiz
            
    #Crea el arbol inicial por defecto
    #E: -
    #S: arbol basico con una pregunta y dos respuestas
    #R: -
    
    def crear_arbol_inicial(self):
        
        respuesta_si = NodoDecision("perro", "respuesta")
        respuesta_no = NodoDecision("computadora", "respuesta")
        
        raiz= NodoDecision("¿Es un animal?", "pregunta", respuesta_si, respuesta_no)
        return raiz
    
    #Devuelve la raiz del arbol
    #E: -
    #S: nodo raiz
    #R: -
    
    def obtener_raiz(self):
        return self.raiz
    
    #Permite que el arbol aprenda una nueva respuesta
    #E: nodo incorrecto, respuesta correcta, nueva pregunta y opcion si/no
    #S: modifica el arbol agregando una nueva pregunta y una nueva respuesta
    #R: respuesta_para_nueva debe ser 'si' o 'no'
    
    def aprender(self, nodo_incorrecto, respuesta_correcta, pregunta_nueva, respuesta_para_nueva):
        
        respuesta_anterior= nodo_incorrecto.texto #guarda la respuesta vieja
        
        nuevo_nodo_respuesta= NodoDecision(respuesta_correcta, 'respuesta') #crean respuestas"respuesta")
        nodo_respuesta_anterior= NodoDecision(respuesta_anterior, "respuesta")
        
        nodo_incorrecto.texto= pregunta_nueva #transformamos el nodo incorrecto en una pregunta
        nodo_incorrecto.tipo_nodo= "pregunta"
        
        if respuesta_para_nueva == "si": #se acomodan las ramas
            nodo_incorrecto.hijo_si= nuevo_nodo_respuesta
            nodo_incorrecto.hijo_no= nodo_respuesta_anterior
        else:
            nodo_incorrecto.hijo_si= nodo_respuesta_anterior
            nodo_incorrecto.hijo_no= nuevo_nodo_respuesta
            
    #Convierte todo el arbol a diccionario
    #E:_
    #S: diccionario con todo el arbol
    #R: el arbol debe tenr una  raiz
    
    def convertir_a_diccionario(self): #convierte el arbol completo a formato guardable
        return self.raiz.convertir_a_diccionario()
    
    #Crea un arbol desde un diccionario
    #E: diccionario carga desde un archivo
    #S: objeto ArbolDecision
    #R: el diccionario debe representar correctamente un arbol
    
    @staticmethod #crea un arbol sin tener que hacer primero un objeto vacio
    def crear_desde_diccionario(datos):
        raiz= NodoDecision.crear_desde_diccionario(datos) #reconstruye la raiz y todos sus hijos
        return ArbolDecision(raiz) #devuelve un arbol completo ya armado
        