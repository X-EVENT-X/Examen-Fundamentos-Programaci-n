# Diccionarios iniciales de ejemplo
planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}
inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}
def leer_opcion():
 while True:
Try:
opcion = int(input("Ingrese opción: "))
if 1 <= opcion <= 6:
     return opcion
else:
     print("Debe seleccionar una opción válida")
     except ValueError:
     print("Debe seleccionar una opción válida") [Opción 1: Cupos por tipo de plandef cupos_tipo(tipo, planes, inscripciones):
     total = 0
for codigo, datos in planes.items():
if datos[1].lower() == [tipo.lower():
     total += inscripciones.get(codigo, [0, 0])[1]
     print(f"El total de cupos disponibles es: {total}") [Opción 2: Búsqueda de planes por rango de preciodef busqueda_precio(p_min, p_max, planes, inscripciones)]:
     resultados = []
for codigo, datos in inscripciones.items():
     precio, cupos = datos
if [p_min] <= precio <= [p_max] and cupos != 0:
     nombre = planes[codigo][0]
     resultados.append(f"{nombre}--{codigo}")
if resultados:
     print(f"Los planes encontrados son: {sorted(resultados)}")
else:
     print("No hay planes en ese rango de precios.") [Función para buscar código (no distingue mayúsculas/minúsculas)def buscar_codigo(codigo, diccionario)]:
     codigo = codigo.upper()
     return codigo in [(key.upper() for key in diccionario.keys())def obtener_codigo_real(codigo, diccionario)]:
    codigo = codigo.upper()
for key in [diccionario.keys]():
 if key.upper() == codigo:
     return key
     return [NoneOpción 3: Actualizar precio de plandef actualizar_precio](codigo, nuevo_precio, inscripciones):
    key = [obtener_codigo_real][(codigo, inscripciones)]
 if key:
     [inscripciones][key][0] = [nuevo_precio]
     return True
else:
     return [FalseOpción 4: [validación def [validar_codigo](codigo, planes, inscripciones)]:
     if not codigo.strip():
         return False
     if buscar_codigo(codigo, planes) or buscar_codigo(codigo, inscripciones):
         return False
         [return Truedef validar_nombre(nombre)]:
         [return bool(nombre.strip())def validar_tipo(tipo)]:
         [return tipo.lower() in ['mensual', 'trimestral', 'anual']def validar_duracion(duracion):
         [return duracion.isdigit() and int(duracion) > 0def validar_sn(valor)]:
         return valor.lower() in ['s', 'n']def validar_horario(horario)]:
         return bool(horario.strip())def validar_precio(precio):
         [return precio.isdigit() and int(precio) > 0def validar_cupos(cupos)]:
         [return cupos.isdigit() and int(cupos) >= 0Función para agregar plandef agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
if [buscar_codigo](codigo, planes) or buscar_codigo(codigo, inscripciones):]
     return False
     [planes[codigo] = [nombre, tipo, int(duracion), acceso_piscina, incluye_clases, horario]]
     [inscripciones[codigo] = [int(precio), int(cupos)]
     return TrueOpción 5: Eliminar plandef eliminar_plan(codigo, planes, inscripciones)]:
     [key_planes = obtener_codigo_real(codigo, planes)]
     [key_insc = obtener_codigo_real(codigo, inscripciones)]
if key_planes and key_insc:
     del planes[key_planes]
     del inscripciones[key_insc]
     return True
else:
     return FalsePrograma principalwhile True:
     print("========== MENÚ PRINCIPAL ==========")
     print("1. Cupos por tipo de plan")
     print("2. Búsqueda de planes por rango de precio")
     print("3. Actualizar precio de plan")
     print("4. Agregar plan")
     print("5. Eliminar plan")
     print("6. Salir")
     print("====================================")
     opcion = leer_opcion()if opcion == 1:
     tipo = input("Ingrese tipo de plan a consultar: ")
     cupos_tipo(tipo, planes, inscripciones)
elif opcion == 2:
    while True:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
            if p_min < 0 or p_max < 0 or p_min > p_max:
                print("Debe ingresar valores enteros válidos")
                continue
            break
        except ValueError:
            print("Debe ingresar valores enteros")
    [busqueda_precio (p_min, p_max, planes, inscripciones)]
elif opcion == 3:
    while True:
        codigo = input("Ingrese código del plan: ")
        nuevo_precio = input("Ingrese nuevo precio: ")
        if not validar_precio(nuevo_precio):
            print("Debe ingresar un precio válido")
            continue
        actualizado = actualizar_precio(codigo, int(nuevo_precio), inscripciones)
        if actualizado:
            print("Precio actualizado")
        else:
            print("El código no existe")
        otro = input("¿Desea actualizar otro precio (s/n)?: ")
        if otro.lower() != 's':
            break
elif opcion == 4:
    codigo = input("Ingrese código del plan: ")
    if not validar_codigo(codigo, planes, inscripciones):
        print("Código inválido o ya existe")
        continue
    nombre = input("Ingrese nombre del plan: ")
    if not validar_nombre(nombre):
        print("Nombre inválido")
        continue
    tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
    if not validar_tipo(tipo):
        print("Tipo inválido")
        continue
    duracion = input("Ingrese duración (meses): ")
    if not validar_duracion(duracion):
        print("Duración inválida")
        continue
    acceso_piscina = input("¿Incluye acceso a piscina? (s/n): ")
    if not validar_sn(acceso_piscina):
        print("Valor inválido para acceso a piscina")
        continue
    incluye_clases = input("¿Incluye clases grupales? (s/n): ")
    if not validar_sn(incluye_clases):
        print("Valor inválido para clases grupales")
        continue
    horario = input("Ingrese horario: ")
    if not validar_horario(horario):
        print("Horario inválido")
        continue
    precio = input("Ingrese precio: ")
    if not validar_precio(precio):
        print("Precio inválido")
        continue
    cupos = input("Ingrese cupos: ")
    if not validar_cupos(cupos):
        print("Cupos inválidos")
        continue
    exito = agregar_plan(
        codigo, nombre, tipo, duracion,
        acceso_piscina.lower() == 's',
        incluye_clases.lower() == 's',
        horario, precio, cupos, planes, inscripciones
    )
    if exito:
        print("Plan agregado")
    else:
        print("El código ya existe")
elif opcion == 5:
     codigo = input("Ingrese código del plan a eliminar: ")
     [eliminado = eliminar_plan(codigo, planes, inscripciones)]
     if eliminado:
         print("Plan eliminado")
    else:
        print("El código no existe")
elif opcion == 6:
     print("Programa finalizado.")
     break