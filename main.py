from clases.herencia1.taxi import Taxi 
from clases.herencia1.auto_particulR import AutoParticular
def main(): 
    #coche = Taxi("123-GTO","Versa",1000,"123-a") 
    #print("-----------------------------------")
    #print(coche) 
    #coche.encender() 
    #coche.subirPasajeros() 
    #coche.acelerar() 
    #coche.frenar() 
    #coche.cobrarCuota() 
    ap=AutoParticular("1230 ","arturo ",18 ," MG","rojo","gym652")
    print(ap)
    ap.subirseAuto()
    ap.arrancara()
    ap.llegardestino()
    ap.bajandoauto()
if __name__ == '__main__': 
    main()