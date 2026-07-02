def ratatuil():
    total = 0
    descuento = 0
    while True:
     menu()
     opcion = input("Ingrese una opción: ")
     if opcion == "1":
         total = bebida(total)
     elif opcion == "2":
         total = postres(total)
     elif opcion == "3":
         total = promociones(total)
     elif opcion == "4":
         pago(total, descuento)
     elif opcion == "5":
         print("Gracias, buen dia")
         break
     else:
         print("Opción no válida.")

def menu():
 print("------------ RATATUIL ----------------")
 print("1. Café y Té")
 print("2. Postres")
 print("3. Promociones")
 print("4. Pago")
 print("5. Salir")
def bebida(total):
 print("--------- CAFE Y TÉ ---------")
 print("1. Capuchino .......... $2.00")
 print("2. Latte frío ......... $3.50")
 print("3. Mocachino .......... $2.75")
 print("4. Té original ........ $3.50")
 print("5. Té vainilla ........ $4.00")
 print("6. Té frutos rojos .... $4.00")
 pedido = input("Seleccione una opción: ")

 if pedido == "1":
     total = total + 2.00
     print("Capuchino agregado.")
 elif pedido == "2":
     total = total + 3.50
     print("Latte frío agregado.")
 elif pedido == "3":
     total = total + 2.75
     print("Mocachino agregado.")
 elif pedido == "4":
     total = total + 3.50
     print("Té original agregado.")
 elif pedido == "5":
     total = total + 4.00
     print("Té vainilla agregado.")
 elif pedido == "6":
     total = total + 4.00
     print("Té frutos rojos agregado.")
 else:
     print("Opción no válida.")
 return total
def postres(total):
 print("----------- POSTRES -----------")
 print("1. Torta de queso clásica .... $4.50")
 print("2. Cheesecake mora ........... $3.50")
 print("3. Cheesecake maracuyá ....... $3.50")
 print("4. Torta de queso pistacho ... $5.00")
 pedido = input("Seleccione una opción: ")

 if pedido == "1":
     total = total + 4.50
     print("Torta clásica agregada.")
 elif pedido == "2":
     total = total + 3.50
     print("Cheesecake mora agregado.")
 elif pedido == "3":
     total = total + 3.50
     print("Cheesecake maracuyá agregado.")
 elif pedido == "4":
     total = total + 5.00
     print("Torta de pistacho agregada.")
 else:
     print("Opción no válida.")
 return total
def promociones(total):
 print("--------- PROMOCIONES ---------")
 print("1. Torta clásica + Capuchino ..... $5.00")
 print("2. Torta clásica + Latte frío .... $5.50")
 print("3. Cheesecake mora + Té original . $5.00")
 print("4. Pistacho + Capuchino .......... $6.00")
 pedido = input("Seleccione una opción: ")

 if pedido == "1":
     total = total + 5.00
     print("Promoción agregada.")
 elif pedido == "2":
     total = total + 5.50
     print("Promoción agregada.")
 elif pedido == "3":
     total = total + 5.00
     print("Promoción agregada.")
 elif pedido == "4":
     total = total + 6.00
     print("Promoción agregada.")
 else:
     print("Opción no válida.")
 return total
def pago(total, descuento):
 print("Método de pago")
 print("1. Efectivo")
 print("2. Tarjeta")
 metodo = input("Seleccione una opción: ")

 if metodo == "1":
     print("Pago en efectivo exitoso.")
 elif metodo == "2":
     print("Pago con tarjeta exitoso")
 else:
     print("Método de pago no válido.")
 subtotal = total
 total = subtotal - descuento

 print(".....................................")
 print("............. FATURA ...............")
 print("Subtotal: $", subtotal)
 if descuento > 0:
     print("Descuento: $", descuento)
     print("Su total a pagar: $", total)
     print("******** Gracias por su compra ********")
     print("*********** Vuelva pronto *************")
ratatuil()
