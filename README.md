# Complementos de Telemática - Pérdida de paquetes

## Nombre
María del Pilar Castillo Antelo

## ¿Qué hace el script?

El script calcula el número de paquetes perdidos y el porcentaje de pérdida de paquetes en una red de comunicaciones a partir del número de paquetes enviados y recibidos. También comprueba que los datos introducidos sean válidos.

## ¿Cómo se ejecuta?

Para ejecutar el programa hay que tener Python instalado y descargar el archivo `perdida_paquetes.py` del repositorio. Después, se abre la terminal en la carpeta donde se ha guardado el archivo y se ejecuta el siguiente comando:

`python perdida_paquetes.py`

Una vez ejecutado, se introduce el número de paquetes enviados y el número de paquetes recibidos.

## ¿Cómo lo he hecho con Copilot?

He utilizado el chat de GitHub Copilot en Visual Studio Code para generar el código inicial.

**Prompt utilizado:**

Crea un script sencillo en Python que simule la pérdida de paquetes en una red de comunicaciones. El programa debe pedir al usuario el número total de paquetes enviados y el número de paquetes recibidos. A partir de estos datos, debe calcular el número de paquetes perdidos y el porcentaje de pérdida de paquetes, mostrando los resultados por pantalla. Utiliza código sencillo, de nivel principiante, con comentarios explicativos y sin librerías externas. Comprueba que los valores introducidos sean válidos.

**Cambios realizados:**

He añadido una estructura condicional (if, elif y else) para que el programa indique si no hay pérdida de paquetes, si la pérdida es baja o si es elevada. He establecido un umbral del 5 % para distinguir entre una pérdida de paquetes baja y una elevada.
