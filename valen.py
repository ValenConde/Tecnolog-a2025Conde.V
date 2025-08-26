carrito = {}  
producto = ""

while producto != "fin":
    producto = input("Ingrese el nombre del producto (o 'fin' para terminar): ")
    if producto != "fin":
        precio = float(input("Ingrese el precio: "))
        carrito[producto] = precio

total = 0
for producto in carrito:
    print(producto, "-", carrito[producto])
    total += carrito[producto]

print("Total de la compra:", total)
print("Elementos en el carrito:", carrito)
