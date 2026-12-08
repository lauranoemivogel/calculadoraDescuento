# Realizar una aplicación que pida al usuario un precio y el 
# porcentaje de descuento que quiere aplicar 
# mostrar en pantalla el precio original, el valor que se descontará
# y el precio con descuento.

precio=0
porcentajeDesc=0.0
precioFinal=0

precio= float(input("Ingrese el valor del articulo "))
porcentajeDesc=float(input("Ingrese el porcentaje de descuento "))/100
precioFinal= precio - (precio*porcentajeDesc)

print(f"El precio a pagar es: {precioFinal} pesos")

