# Calcula cuántos paquetes se han perdido y el porcentaje de pérdida.

# Pedimos el número total de paquetes enviados y comprobamos que sea positivo.
while True:
    try:
        paquetes_enviados = int(input("Introduce el número de paquetes enviados: "))

        if paquetes_enviados > 0:
            break
        else:
            print("El número de paquetes enviados debe ser mayor que cero.")
    except ValueError:
        print("Introduce un número entero válido.")

# Los paquetes recibidos no pueden ser negativos ni superar los enviados.
while True:
    try:
        paquetes_recibidos = int(input("Introduce el número de paquetes recibidos: "))

        if 0 <= paquetes_recibidos <= paquetes_enviados:
            break
        else:
            print("Los paquetes recibidos deben estar entre 0 y los enviados.")
    except ValueError:
        print("Introduce un número entero válido.")

# Calculamos los paquetes perdidos y su porcentaje sobre los enviados.
paquetes_perdidos = paquetes_enviados - paquetes_recibidos
porcentaje_perdida = paquetes_perdidos / paquetes_enviados * 100

print("Paquetes perdidos:", paquetes_perdidos)
print("Porcentaje de pérdida: {:.2f}%".format(porcentaje_perdida))

# Evaluamos el estado de la conexión
if porcentaje_perdida == 0:
    print("¡Conexión sin pérdida de paquetes!")
elif porcentaje_perdida <= 5:
    print("Conexión con pérdida baja.")
else:
    print("Advertencia: pérdida de paquetes elevada...")