# Gestor-de-gastos-compartidos

Compartir gastos entre varias personas es bastante común, pagar una suscripción, una salida o un viaje entre familia o amigos y en muchas ocasiones algunas personas pagan diferentes cantidades en momentos diferentes. Este programa permite registrar los gastos de cada integrante, indicando quién pagó, cuánto y entre cuántos se divide, calcula cuánto le corresponde a cada persona y determina los balances (quién debe y a quién le deben). Cada gasto se guarda automáticamente en un archivo de texto y se vuelve a cargar al iniciar el programa, por lo que el historial no se pierde. Además, el usuario puede consultar balances e historial, buscar gastos por una palabra y generar un reporte en un archivo de texto.

# Algoritmo

**Entradas**

opción - cadena  
descripción - cadena  
monto_total - numero_decimal  
cantidad_de_participantes - numero_entero  
participantes - cadena  
quien_pagó - cadena  
palabra - cadena  

**Proceso**
```
1.  INICIO
2.  DEFINIR personas, montos_gastos, pagadores_gastos, participantes_gastos, descripciones_gastos
3.  SI existe el archivo gastos.txt
    3.1.  PARA CADA línea del archivo
        3.1.1.  SEPARAR descripción, monto_total, quien_pagó y participantes
        3.1.2.  SI la línea es válida
            3.1.2.1.  ACTUALIZAR balances
            3.1.2.2.  AGREGAR gasto a las listas
    3.2.  MOSTRAR cuántos gastos se cargaron
4.  MOSTRAR menú (1. Registrar gasto 2. Ver balances 3. Ver historial de gastos 4. Buscar gastos 5. Generar reporte 6. Salir)
5.  PEDIR opción
6.  MIENTRAS opción != 6
    6.1.  SI opción = 1
        6.1.1.  PEDIR descripción, monto_total (mayor a 0) y participantes (mínimo 2, sin repetir)
        6.1.2.  PEDIR quien_pagó (debe ser uno de los participantes)
        6.1.3.  Dividir monto_total / cantidad_de_participantes
        6.1.4.  GUARDAR en monto_individual
        6.1.5.  PARA CADA participante
            6.1.5.1.  SI la persona es nueva, AGREGAR con balance = 0
            6.1.5.2.  SI participante = quien_pagó
                6.1.5.2.1.  SUMAR balance + (monto_total - monto_individual)
            6.1.5.3.  SI NO
                6.1.5.3.1.  RESTAR balance - monto_individual
            6.1.5.4.  GUARDAR en balance(participante)
        6.1.6.  AGREGAR gasto a las listas
        6.1.7.  GUARDAR gasto en gastos.txt
    6.2.  SI opción = 2
        6.2.1.  PARA CADA persona
            6.2.1.1.  SI balance > 0, MOSTRAR "le deben"
            6.2.1.2.  SI balance < 0, MOSTRAR "debe"
            6.2.1.3.  SI balance = 0, MOSTRAR "está a mano"
    6.3.  SI opción = 3
        6.3.1.  MOSTRAR historial de gastos, cantidad de gastos y gasto total acumulado
    6.4.  SI opción = 4
        6.4.1.  PEDIR palabra
        6.4.2.  PARA CADA gasto
            6.4.2.1.  SI palabra está en la descripción, MOSTRAR gasto
    6.5.  SI opción = 5
        6.5.1.  ESCRIBIR balances e historial en reporte_gastos.txt
    6.6.  SI opción no es válida, MOSTRAR mensaje de error
    6.7.  MOSTRAR menú
    6.8.  PEDIR opción
7.  FIN
```

**Salidas**

balance - numero_decimal  
monto_individual - numero_decimal  
archivo de texto

# Instrucciones de uso

Descargar el archivo main.py.
Correrlo en la terminal, desde la carpeta donde está el archivo:
```
python main.py
```
Elegir una opción del menú escribiendo su número:

1. Registrar gasto: pide la descripción, el monto total, la cantidad de participantes (mínimo 2), el nombre de cada uno y quién pagó.
2. Ver balances: muestra quién debe y a quién le deben.
3. Ver historial de gastos: muestra todos los gastos registrados y el total acumulado.
4. Buscar gastos: busca gastos por una palabra de la descripción.
5. Generar reporte: crea el archivo reporte_gastos.txt con el resumen.
6. Salir.
Cada gasto se guarda solo en gastos.txt, en la carpeta desde la que se ejecuta el programa, y se carga automáticamente la siguiente vez que se abre. Para empezar desde cero, borrar ese archivo.

El programa muestra instrucciones en pantalla y no usa bibliotecas externas, solo os, que viene con Python.
