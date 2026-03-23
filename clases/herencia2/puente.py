from clases.herencia1.estructuras import Estructura

class Puente(Estructura):
    def __init__(self, nombre, material, altura, estado,longitud):
        super().__init__(nombre, material, altura, estado)
        self.longitud=longitud
        
    def __str__(self):
        return super().__str__()+" "+str(self.longitud)
    
    def soportarCarga(self):
        print("el puente está soportando carga")