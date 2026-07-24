from datetime import datetime
from conexion import mascotas

def mostrar(m):
    print("----------------------------")
    print("Nombre:", m["nombre"])
    print("Especie:", m["especie"], "Raza:", m["raza"])
    print("Peso:", m["peso_kg"], "kg  Activo:", m["activo"])
    print("Fecha nacimiento:", m["fecha_nacimiento"].strftime("%d-%m-%Y"))
    print("Dueño:", m["dueño"]["nombre"], "-", m["dueño"]["telefono"], "-", m["dueño"]["direccion"])
    print("Tratamientos:")
    for t in m["historial_tratamientos"]:
        print("  -", t["fecha"].strftime("%d-%m-%Y"), t["tipo"], t["descripcion"], "$" + str(t["costo"]))
    print("----------------------------")


def crear():
    print("Ingrese los datos de la mascota")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    raza = input("Raza: ")
    peso = float(input("Peso kg: "))
    activo_txt = input("Activo? (s/n): ")
    activo = True if activo_txt == "s" else False
    fecha_txt = input("Fecha nacimiento (dd-mm-aaaa): ")
    fecha_nac = datetime.strptime(fecha_txt, "%d-%m-%Y")

    print("Datos del dueño")
    nombre_dueño = input("Nombre dueño: ")
    tel_dueño = input("Telefono dueño: ")
    dir_dueño = input("Direccion dueño: ")

    historial = []
    while True:
        resp = input("Agregar tratamiento? (s/n): ")
        if resp != "s":
            break
        f = input("  Fecha tratamiento (dd-mm-aaaa): ")
        f = datetime.strptime(f, "%d-%m-%Y")
        tipo = input("  Tipo: ")
        desc = input("  Descripcion: ")
        vet = input("  Veterinario: ")
        costo = int(input("  Costo: "))
        historial.append({"fecha": f, "tipo": tipo, "descripcion": desc, "veterinario": vet, "costo": costo})

    doc = {
        "nombre": nombre,
        "especie": especie,
        "raza": raza,
        "peso_kg": peso,
        "activo": activo,
        "fecha_nacimiento": fecha_nac,
        "dueño": {"nombre": nombre_dueño, "telefono": tel_dueño, "direccion": dir_dueño},
        "historial_tratamientos": historial
    }

    mascotas.insert_one(doc)
    print("Mascota creada")


def listar():
    todas = mascotas.find()
    for m in todas:
        mostrar(m)


def buscar_comparacion():
    print("Campos: peso_kg, activo, especie")
    campo = input("Campo: ")
    print("1 $gt  2 $lt  3 $gte  4 $lte  5 $ne  6 $in")
    op = input("Operador: ")

    if op == "1":
        operador = "$gt"
    elif op == "2":
        operador = "$lt"
    elif op == "3":
        operador = "$gte"
    elif op == "4":
        operador = "$lte"
    elif op == "5":
        operador = "$ne"
    elif op == "6":
        operador = "$in"
    else:
        print("opcion no valida")
        return

    if operador == "$in":
        valores_txt = input("Valores separados por coma: ")
        valores = valores_txt.split(",")
        valores = [v.strip() for v in valores]
        filtro = {campo: {operador: valores}}
    else:
        valor = input("Valor: ")
        # tratar de convertir a numero si se puede
        try:
            valor = float(valor)
        except:
            pass
        filtro = {campo: {operador: valor}}

    resultados = mascotas.find(filtro)
    for m in resultados:
        mostrar(m)


def buscar_regex():
    print("Campos de texto: nombre, especie, raza")
    campo = input("Campo: ")
    patron = input("Texto a buscar: ")
    filtro = {campo: {"$regex": patron, "$options": "i"}}
    resultados = mascotas.find(filtro)
    for m in resultados:
        mostrar(m)


def buscar_fechas():
    f1 = input("Fecha inicio (dd-mm-aaaa): ")
    f2 = input("Fecha fin (dd-mm-aaaa): ")
    f1 = datetime.strptime(f1, "%d-%m-%Y")
    f2 = datetime.strptime(f2, "%d-%m-%Y")
    filtro = {"fecha_nacimiento": {"$gte": f1, "$lte": f2}}
    resultados = mascotas.find(filtro)
    for m in resultados:
        mostrar(m)


def buscar_subdoc():
    print("1 buscar por dueño")
    print("2 buscar por tipo de tratamiento")
    op = input("Opcion: ")

    if op == "1":
        nombre = input("Nombre del dueño: ")
        filtro = {"dueño.nombre": {"$regex": nombre, "$options": "i"}}
        resultados = mascotas.find(filtro)
        for m in resultados:
            mostrar(m)
    elif op == "2":
        tipo = input("Tipo tratamiento: ")
        filtro = {"historial_tratamientos.tipo": {"$regex": tipo, "$options": "i"}}
        resultados = mascotas.find(filtro)
        for m in resultados:
            mostrar(m)
    else:
        print("opcion no valida")


def actualizar_raiz():
    nombre = input("Nombre de la mascota: ")
    m = mascotas.find_one({"nombre": nombre})
    if m == None:
        print("no existe esa mascota")
        return

    print("Antes:")
    mostrar(m)

    campo = input("Campo a actualizar (peso_kg, activo, raza, especie): ")
    nuevo_valor = input("Nuevo valor: ")

    if campo == "peso_kg":
        nuevo_valor = float(nuevo_valor)
    if campo == "activo":
        nuevo_valor = True if nuevo_valor == "s" else False

    mascotas.update_one({"_id": m["_id"]}, {"$set": {campo: nuevo_valor}})

    print("Despues:")
    mostrar(mascotas.find_one({"_id": m["_id"]}))


def actualizar_subdoc():
    nombre = input("Nombre de la mascota: ")
    m = mascotas.find_one({"nombre": nombre})
    if m == None:
        print("no existe esa mascota")
        return

    print("Antes:")
    mostrar(m)

    print("1 cambiar telefono del dueño")
    print("2 agregar tratamiento nuevo")
    op = input("Opcion: ")

    if op == "1":
        tel = input("Telefono nuevo: ")
        mascotas.update_one({"_id": m["_id"]}, {"$set": {"dueño.telefono": tel}})
    elif op == "2":
        f = input("Fecha tratamiento (dd-mm-aaaa): ")
        f = datetime.strptime(f, "%d-%m-%Y")
        tipo = input("Tipo: ")
        desc = input("Descripcion: ")
        vet = input("Veterinario: ")
        costo = int(input("Costo: "))
        nuevo = {"fecha": f, "tipo": tipo, "descripcion": desc, "veterinario": vet, "costo": costo}
        mascotas.update_one({"_id": m["_id"]}, {"$push": {"historial_tratamientos": nuevo}})
    else:
        print("opcion no valida")
        return

    print("Despues:")
    mostrar(mascotas.find_one({"_id": m["_id"]}))


def eliminar():
    nombre = input("Nombre de la mascota a eliminar: ")
    m = mascotas.find_one({"nombre": nombre})
    if m == None:
        print("no existe esa mascota")
        return

    mostrar(m)
    conf = input("Seguro que quiere eliminar? (s/n): ")
    if conf == "s":
        mascotas.delete_one({"_id": m["_id"]})
        print("mascota eliminada")
    else:
        print("no se elimino")


# menu principal
while True:
    print("")
    print("1 Crear mascota")
    print("2 Listar mascotas")
    print("3 Buscar con operador de comparacion")
    print("4 Buscar con regex")
    print("5 Buscar por rango de fechas")
    print("6 Buscar en subdocumento o array")
    print("7 Actualizar campo raiz")
    print("8 Actualizar subdocumento o array")
    print("9 Eliminar mascota")
    print("0 Salir")

    opcion = input("Opcion: ")

    if opcion == "1":
        crear()
    elif opcion == "2":
        listar()
    elif opcion == "3":
        buscar_comparacion()
    elif opcion == "4":
        buscar_regex()
    elif opcion == "5":
        buscar_fechas()
    elif opcion == "6":
        buscar_subdoc()
    elif opcion == "7":
        actualizar_raiz()
    elif opcion == "8":
        actualizar_subdoc()
    elif opcion == "9":
        eliminar()
    elif opcion == "0":
        print("Chao")
        break
    else:
        print("opcion no valida")
