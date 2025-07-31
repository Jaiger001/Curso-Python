def esEspecial(iNum):
    bcumplio = False
    if iNum == 10:
        print("El numero ingresado es 10")
        bcumplio = True
    elif iNum == 7:
        print("¡Se ingreso un comodin!")
        bcumplio = True
    return bcumplio

def evaluaNumero(iNumero):
    if esEspecial(iNumero) == False:
       if iNumero % 2 == 0:
          print("El numero es Par")
    else:
            print("El numero Impar")

def main():
    print("Hola....Es un programa para evaluar un numero si es Par o Impar\n")
    inumero = int(input("Ingrese un numero: "))
    evaluaNumero(inumero)

if __name__ == "__main__":
    main()
