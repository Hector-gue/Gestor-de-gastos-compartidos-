# El programa es un gestor de gastos entre 2 o mas personas.

# Referencia: https://docs.python.org/3/library/os.html
import os


def mostrar_menu():
    # Muestra un menu que le permite al usuario elegir una opcion.
    print("\n1. - Registrar gasto")
    print("2. - Ver balances")
    print("3. - Ver historial de gastos")
    print("4. - Buscar gastos")
    print("5. - Generar reporte")
    print("6. - Salir")
    opcion = input("Ingrese una opción: ").strip()
    return opcion


def calcular_monto_individual(monto_total, cantidad_de_participantes):
    # Define cuanto le corresponde pagar a cada persona.
    monto_individual = monto_total / cantidad_de_participantes
    return monto_individual


def calcular_balance_persona(balance_persona, monto_individual):
    # Balance de una persona que NO hizo el pago inicial.
    balance_persona = balance_persona - monto_individual
    return balance_persona


def calcular_balance_persona_que_pago(
    balance_persona, monto_total, monto_individual
):
    # Balance de la persona que hizo el pago inicial, tambien le toca su parte.
    balance_persona = balance_persona + monto_total - monto_individual
    return balance_persona


def pedir_descripcion():
    # Descripcion de una palabra del gasto.
    descripcion = input("Descripción del gasto: ").strip()
    while descripcion == "":
        print("La descripción no puede estar vacía")
        descripcion = input("Descripción del gasto: ").strip()
    return descripcion.capitalize()


def pedir_monto_total():
    # Pregunta por la cantidad de dinero que pagaron.
    monto_total = float(input("Ingrese el monto total del gasto: "))
    while monto_total <= 0:
        print("El monto debe ser mayor a 0")
        monto_total = float(input("Ingrese el monto total del gasto: "))
    return monto_total


def pedir_participantes():
    # Pregunta cuantas personas participaron y guarda sus nombres en una lista.
    cantidad_de_participantes = int(
        input("Ingrese la cantidad de participantes: ")
    )
    while cantidad_de_participantes < 2:
        print("La cantidad de personas debe ser de al menos 2")
        cantidad_de_participantes = int(
            input("Ingrese la cantidad de participantes: ")
        )

    participantes = []
    while len(participantes) < cantidad_de_participantes:
        nombre = input(
            "Nombre del participante " + str(len(participantes) + 1) + ": "
        )
        nombre = nombre.strip().title()
        if nombre == "":
            print("El nombre no puede estar vacío")
        elif not nombre.replace(" ", "").isalpha():
            print("El nombre solo puede tener letras")
        elif nombre in participantes:
            print("Ese nombre ya fue ingresado en este gasto")
        else:
            participantes.append(nombre)
    return participantes


def quien_pago(participantes):
    # Pide el nombre de quien pagó; debe estar en la lista de
    # participantes.
    pagador = input("Quién pagó? ").strip().title()
    while pagador not in participantes:
        print("Esa persona no está entre los participantes:", participantes)
        pagador = input("Quién pagó? ").strip().title()
    return pagador


def obtener_indice_persona(personas, nombre):
    # Busca a la persona en la lista de nombres.
    # Si es nueva, la agrega con balance 0.
    for i in range(len(personas)):
        if personas[i][0] == nombre:
            return i
    personas.append([nombre, 0])
    return len(personas) - 1


def actualizar_balances(
    personas, participantes, pagador, monto_total, monto_individual
):
    # Recorre a los participantes y actualiza el balance de cada uno.
    for persona in participantes:
        i = obtener_indice_persona(personas, persona)
        if persona == pagador:
            personas[i][1] = calcular_balance_persona_que_pago(
                personas[i][1], monto_total, monto_individual
            )
        else:
            personas[i][1] = calcular_balance_persona(
                personas[i][1], monto_individual
            )


def acumular_gastos(
    montos_gastos,
    pagadores_gastos,
    participantes_gastos,
    descripciones_gastos,
    monto_total,
    pagador,
    participantes,
    descripcion,
):
    # Guarda el gasto en las listas del historial.
    montos_gastos.append(monto_total)
    pagadores_gastos.append(pagador)
    participantes_gastos.append(participantes)
    descripciones_gastos.append(descripcion)


def redondear_a_2_decimales(valor):
    # Deja el numero con 2 decimales.
    return int(valor * 100 + 0.5) / 100


def mostrar_balances(personas):
    # Muestra el balance de cada persona registrada.
    if len(personas) == 0:
        print("Todavía no hay personas registradas.")
        return
    print("\n--- Balances ---")
    for nombre, balance in personas:
        balance = round(balance, 2)
        if balance > 0:
            print(nombre, ": le deben $", redondear_a_2_decimales(balance))
        elif balance < 0:
            print(nombre, ": debe $", redondear_a_2_decimales(-balance))
        else:
            print(nombre, ": está a mano")


def mostrar_historial(
    montos_gastos,
    pagadores_gastos,
    participantes_gastos,
    descripciones_gastos,
):
    # Muestra todos los gastos registrados.
    if len(montos_gastos) == 0:
        print("Todavía no hay gastos registrados.")
        return
    print("\n--- Historial de gastos ---")
    for i in range(len(montos_gastos)):
        print(
            "Gasto",
            i + 1,
            "-",
            (descripciones_gastos[i]),
            "- Pagó:",
            pagadores_gastos[i],
            "- Monto: $",
            montos_gastos[i],
        )
        print("Participantes:", ", ".join(participantes_gastos[i]))
    print("Cantidad de gastos:", len(montos_gastos))
    print("Gasto total acumulado: $", sum(montos_gastos))


def buscar_gastos(descripciones_gastos, montos_gastos, pagadores_gastos):
    # Permite buscar los gastos
    palabra = input("Palabra a buscar: ").strip().lower()
    while palabra == "":
        print("La palabra no puede estar vacía")
        palabra = input("Palabra a buscar: ").strip().lower()
    encontrados = 0
    for i in range(len(descripciones_gastos)):
        if palabra in descripciones_gastos[i].lower():
            print(
                "Gasto",
                i + 1,
                "-",
                descripciones_gastos[i],
                "- Pagó:",
                pagadores_gastos[i],
                "- $",
                montos_gastos[i],
            )
            encontrados += 1
    if encontrados == 0:
        print("No se encontraron gastos con esa palabra.")


def guardar_gasto(descripcion, monto_total, pagador, participantes):
    # Agrega un gasto al final del archivo gastos.txt.
    with open("gastos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(
            descripcion
            + ";"
            + str(monto_total)
            + ";"
            + pagador
            + ";"
            + ",".join(participantes)
            + "\n"
        )


def cargar_gastos(
    personas,
    montos_gastos,
    pagadores_gastos,
    participantes_gastos,
    descripciones_gastos,
):
    # Lee gastos.txt (si existe) y reconstruye balances e historial.
    # Regresa cuantos gastos se cargaron.
    # Referencia: https://docs.python.org/3/library/os.path.html#os.path.exists
    if not os.path.exists("gastos.txt"):
        return 0
    cargados = 0
    with open("gastos.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea == "":
                continue
            # rsplit para que la descripcion pueda traer ";"
            partes = linea.rsplit(";", 3)
            if len(partes) != 4:
                continue
            descripcion, monto_texto, pagador, participantes_texto = partes
            participantes = participantes_texto.split(",")
            try:
                monto_total = float(monto_texto)
            except ValueError:
                continue
            if (
                monto_total <= 0
                or len(participantes) < 2
                or pagador not in participantes
            ):
                continue
            monto_individual = calcular_monto_individual(
                monto_total, len(participantes)
            )
            actualizar_balances(
                personas, participantes, pagador, monto_total, monto_individual
            )
            acumular_gastos(
                montos_gastos,
                pagadores_gastos,
                participantes_gastos,
                descripciones_gastos,
                monto_total,
                pagador,
                participantes,
                descripcion,
            )
            cargados += 1
    return cargados


def exportar_reporte(
    personas,
    montos_gastos,
    pagadores_gastos,
    participantes_gastos,
    descripciones_gastos,
):
    # Genera un reporte resumido.
    with open("reporte_gastos.txt", "w", encoding="utf-8") as archivo:
        archivo.write("REPORTE DE GASTOS \n")
        archivo.write("Cantidad de gastos: " + str(len(montos_gastos)) + "\n")
        archivo.write(
            "Gasto total acumulado: $"
            + str(redondear_a_2_decimales(sum(montos_gastos)))
            + "\n"
        )
        archivo.write("Balances\n")
        if len(personas) == 0:
            archivo.write("No hay personas registradas.\n")
        else:
            for nombre, balance in personas:
                balance_red = round(balance, 2)
                if balance_red > 0:
                    archivo.write(
                        nombre + ": le deben $" + str(balance_red) + "\n"
                    )
                elif balance_red < 0:
                    archivo.write(
                        nombre + ": debe $" + str(-balance_red) + "\n"
                    )
                else:
                    archivo.write(nombre + ": esta a mano\n")
        archivo.write("Historial \n")
        for i in range(len(montos_gastos)):
            archivo.write(
                str(i + 1)
                + ". "
                + descripciones_gastos[i]
                + "\n"
                "Pago: "
                + pagadores_gastos[i]
                + "\n"
                "Monto: $"
                + str(montos_gastos[i])
                + "\n"
                "Participantes: "
                + ", ".join(participantes_gastos[i])
                + "\n"
            )
    print("Reporte guardado en reporte_gastos.txt")


# Listas del programa (se mantienen "paralelas": misma posicion =
# misma persona / mismo gasto)
personas = []  # matriz: [nombre, balance] por persona
montos_gastos = []  # monto de cada gasto registrado
pagadores_gastos = []  # quien pago cada gasto
participantes_gastos = []  # es la lista de los participantes del gasto i
descripciones_gastos = []  # es la lista con las descripciones de los gastos

cargados = cargar_gastos(
    personas,
    montos_gastos,
    pagadores_gastos,
    participantes_gastos,
    descripciones_gastos,
)
if cargados > 0:
    print("Se cargaron", cargados, "gastos de gastos.txt")

salir = False


while not salir:
    opcion = mostrar_menu()

    if opcion == "1":
        descripcion = pedir_descripcion()
        monto_total = pedir_monto_total()
        participantes = pedir_participantes()
        pagador = quien_pago(participantes)
        monto_individual = calcular_monto_individual(
            monto_total, len(participantes)
        )
        print(
            "El monto individual es: ",
            redondear_a_2_decimales(monto_individual),
        )
        actualizar_balances(
            personas, participantes, pagador, monto_total, monto_individual
        )
        acumular_gastos(
            montos_gastos,
            pagadores_gastos,
            participantes_gastos,
            descripciones_gastos,
            monto_total,
            pagador,
            participantes,
            descripcion,
        )
        guardar_gasto(descripcion, monto_total, pagador, participantes)
        print("Gasto registrado correctamente.")

    elif opcion == "2":
        mostrar_balances(personas)

    elif opcion == "3":
        mostrar_historial(
            montos_gastos,
            pagadores_gastos,
            participantes_gastos,
            descripciones_gastos,
        )

    elif opcion == "4":
        buscar_gastos(descripciones_gastos, montos_gastos, pagadores_gastos)

    elif opcion == "5":
        exportar_reporte(
            personas,
            montos_gastos,
            pagadores_gastos,
            participantes_gastos,
            descripciones_gastos,
        )

    elif opcion == "6":
        salir = True
        print("Saliendo del programa")

    else:
        print("Opcion no valida, intente de nuevo")
