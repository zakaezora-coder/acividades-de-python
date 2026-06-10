#se ingresa el nombre del cliente, el producto que desea comprar, el precio del producto y la cantidad que desea comprar. Luego se muestra un resumen de la compra con el total a pagar.
nomre_cliemte = input("Ingrese el nombre del cliente: ")
producto = input("Ingrese el producto que desea comprar: ")
precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad que desea comprar: "))
IVA = 0.16

#imprimir el resumen de la compra el nombre del cliente, el producto, el precio unitario, la cantidad y el total a pagar y el total a pagar con iva incluido. el total a pagar se calcula multiplicando el precio por la cantidad y sumando el iva al resultado. el iva se calcula multiplicando el precio por la cantidad y luego por el iva.
print('-----------------------------------')
print(f"Cliente: {nomre_cliemte}")
print(f"Producto: {producto}")
print(f"Precio unitario: ${precio:.2f}")
print(f"Cantidad: {cantidad}")
total = precio * cantidad * (1 + IVA)
print(f"Total: ${total:.2f}")
print('-----------------------------------')

