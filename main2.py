def es_par_o_impar(numero):
  """Verifica si un número es par o impar.

  Args:
    numero: El número a verificar.

  Returns:
    'Par' si el número es par, 'Impar' si es impar.
  """
  if numero % 2 == 0:
    return "Par"
  else:
    return "Impar"

# Obtener entrada del usuario
numero_ingresado = int(input("Ingrese un número: "))

# Verificar y mostrar el resultado
resultado = es_par_o_impar(numero_ingresado)
print(f"El número {numero_ingresado} es {resultado}.")
