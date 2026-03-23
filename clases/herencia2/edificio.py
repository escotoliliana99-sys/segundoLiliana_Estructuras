from clases.herencia1.estructuras import Estructura

class Edificio(Estructura):
    def __init__(self, nombre, material, altura, estado,numeropisos):
        super().__init__(nombre, material, altura, estado)
        self.numeropisos=numeropisos
        
    def __str__(self):
        return super().__str__()+" "+str(self.numeropisos)
    
    def alojarPersonas(self):
        print("el edificio está alojando personas")