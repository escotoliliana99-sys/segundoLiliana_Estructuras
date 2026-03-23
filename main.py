from clases.herencia2.edificio import Edificio
from clases.herencia2.puente import Puente

def main():
    ed=Edificio("edificio","acero estructural","10m","desgastado","5m")
    print(ed)
    ed.alojarPersonas()
    
    pt=Puente("puente","concreto","25m","En construcción","120m")
    print(pt)
    pt.soportarCarga()
    
if __name__=='__main__':
    main()