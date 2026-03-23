class Estructura(object):
    def __init__(self,nombre, material,altura,estado):
        self.nombre=nombre
        self.material=material
        self.altura=altura
        self.estado=estado
    
    def __str__(self):
        return self.nombre+" "+self.material+" "+str(self.altura)+" "+self.estado
    
    def construir(self):
        print("construyendo")
    
    def inspeccionar(self):
        print("inspeccionando")
        
    def mostarInformacion(self):
        print("mostrando información")
    