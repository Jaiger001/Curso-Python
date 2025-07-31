class Numero:
    def __init__ (self, numero):
        self.numero = numero
    def evaluarNumero(self):
        if self.numero & 1:
            print("El numero es impar")
            if self.numero == 7:
                print("\nEl numero ingresado es un comodin")
        else:
            print("El numnero es par")
            if self.numero == 10:
                print("\nEl numero imgresado es 10")
    
    def sumar(self,numeroasumar):
        return self.numero + numeroasumar

if __name__ == "__main__":
    numeroaevaluar = Numero(int(input("Ingrese un numero: ")))
    numeroaevaluar.evaluarNumero()
    sumarealizada = numeroaevaluar.sumar(int(input("Ingrese un numero: ")))
    print(f"La suma realizada es: {sumarealizada}")
