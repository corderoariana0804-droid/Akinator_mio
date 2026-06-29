#Clase que representa cada nodo del arbol de decisión

class NodoDecision: #representa cada cajita del arbol
    #Construir la clase
    #E: texto del modo, tipo del modo, hijo sí e hijo no
    #S: crea un nodo de decision
    #R: el tipo debe de ser pregunta o respuesta
    def __init__(self, texto, tipo_nodo='respuesta', hijo_si=None, hijo_no=None):
        self.texto = texto
        self.tipo_nodo = tipo_nodo #amnos guardan la direccion de a donde va el arbol dependiendo la respuesta
        self.hijo_si = hijo_si
        self.hijo_no = hijo_no

    #Verifico si el nodo actual es una pregunta
    #E:-
    #S: boolean
    #R:-
    def es_pregunta(self):
        return self.tipo_nodo == 'pregunta'

    #Verifica si el nodo actual es una respuesta 
    #E:-
    #S: boolean
    #R:-
    def es_respuesta(self):
        return self.tipo_nodo== 'respuesta'
    
    #Convierte el nodo a un diccionario
    #E:-
    #S: diccionario con la información del nodo
    #R: si es pregunta debe de tener hijos
    
    def convertir_a_diccionario(self):
        
        #Si el nodo es respuesta final
        if self.es_respuesta():
            return {'tipo': 'respuesta', 'texto': self.texto}
        
        #Si el nodo es respuesta final
        if self.es_pregunta():
            return {'tipo': 'pregunta', 'texto': self.texto, 'si': self.hijo_si.convertir_a_diccionario(),'no': self.hijo_no.convertir_a_diccionario()}
        
    #Crea un nodo desde un diccionario
    #E: diccionario con la información del nodo
    #S: objeto ModoDecision
    #R: el diccionario dene de tener formato correcto
    
    @staticmethod #El metodo pertenece a la clase pero no ocupa un self, es decir no ocupa un objeto de la clase para ser llamado
    def crear_desde_diccionario(datos): #Toma el json y reconstruye el arbol por completo
        
        #Si el nodo es una respuesta
        if datos['tipo'] == 'respuesta':
            return NodoDecision(datos['texto'], 'respuesta')
        
        #Si el nodo es una pregunta
        hijo_si = NodoDecision.crear_desde_diccionario(datos['si']) 
        hijo_no = NodoDecision.crear_desde_diccionario(datos['no'])
        
        return NodoDecision(datos['texto'], 'pregunta', hijo_si, hijo_no)