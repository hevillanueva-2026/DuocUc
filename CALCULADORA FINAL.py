
print ("=== calculadora ===")

num1 = int(input("ingrese el primer numero"))
num2 = int(input("ingrese el segundo numero"))

while True:
  print ("menu de opcion")
  print ("1. suma")
  print ("2. resta")
  print ("3. multiplicacion")
  print ("4. division")
  print ("5. salir")

  opcion = int(input("ingrese una opcion"))

  if opcion == 1:
    print("la suma es:", num1 + num2)
    break
  elif opcion == 2:
    print("la resta es:", num1 - num2)
    break
  elif opcion == 3:
    print("la multiplicacion es:", num1 * num2)
    break
  elif opcion == 4:
    print("la division es:", num1 / num2)
    break
  elif opcion == 5:
    print("saliendo del programa")
    break
  else:
    print("opcion invalida")