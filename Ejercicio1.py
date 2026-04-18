#Pseudocodigo
#Alumno Michael Barrios
#Ejercicio 1: tienda de videojuegos
#Crear un programa que aplique descuentos al consumidor si el valor del prodcuto es mayor a 500, asi tambien si es miembro vip pregutnarle y aplicar descuento del 15%
#inicio
precio_producto = float(input("Ingrese el precio del producto: "))
if precio_producto >= 500:
    descuento = precio_producto * 0.10
    precio_con_descuento = precio_producto - descuento
    print(f"El precio con descuento es: {precio_con_descuento}")
else:
    print("No se aplica descuento por precio.") 

vip = input("¿Es miembro VIP? (si/no): ").strip().lower()
if vip == "si":
    descuento_vip = precio_producto * 0.15
    precio_con_descuento_vip = precio_producto - descuento_vip
    print(f"El precio con descuento VIP es: {precio_con_descuento_vip}")
elif vip == "no":
    print("No se aplica descuento VIP.")
else:
    print("Respuesta inválida. Por favor, ingrese 'si' o 'no'.")
if precio_producto < 500 and vip == "no":
    print(f"El precio final es: {precio_producto}") 
