
productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 5, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
}

stock = {
    'M001': [32990, 121], 'M002': [5990, 0], 'M003': [5490, 25],
    'M004': [7990, 5], 'M005': [11990, 7], 'M006': [24990, 33]
}

def menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Unidades por categoría\n2. Búsqueda por precio\n3. Actualizar precio")
    print("4. Agregar producto\n5. Eliminar producto\n6. Salir")
    return input("Seleccione opción: ")

def procesar_unidades_por_categoria():
    cat_input = input("Ingrese categoría: ").lower()
    total = sum(stock[cod][1] for cod, info in productos.items() if info[1].lower() == cat_input)
    print(f"El total de unidades disponibles es: {total}" if total > 0 else "Categoría no encontrada.")

def procesar_busqueda_precio():
    try:
        p_min, p_max = int(input("Precio mínimo: ")), int(input("Precio máximo: "))
        encontrados = sorted([f"{productos[c][0]}--{c}" for c in stock if p_min <= stock[c][0] <= p_max and stock[c][1] > 0])
        print(f"Productos encontrados: {encontrados}" if encontrados else "No hay productos en ese rango.")
    except ValueError:
        print("Error: Ingrese números enteros.")

def procesar_actualizar_precio():
    cod = input("Código del producto: ").upper()
    if cod in stock:
        try:
            stock[cod][0] = int(input("Nuevo precio: "))
            print("Precio actualizado correctamente.")
        except ValueError:
            print("Precio inválido.")
    else:
        print("El código no existe.")

def procesar_agregar_producto():
    cod = input("Código nuevo: ").upper()
    if cod not in productos:
        try:
            nom = input("Nombre: ")
            cat = input("Categoría: ")
            mar = input("Marca: ")
            peso = float(input("Peso (kg): "))
            imp = input("¿Importado? (s/n): ").lower() == 's'
            cach = input("¿Cachorro? (s/n): ").lower() == 's'
            prec = int(input("Precio: "))
            unid = int(input("Unidades: "))
            productos[cod] = [nom, cat, mar, peso, imp, cach]
            stock[cod] = [prec, unid]
            print("Producto agregado con éxito.")
        except ValueError:
            print("Error en el formato de los datos.")
    else:
        print("El código ya existe.")

def procesar_eliminar_producto():
    cod = input("Código a eliminar: ").upper()
    if cod in productos:
        del productos[cod], stock[cod]
        print("Producto eliminado.")
    else:
        print("El código no existe.")

def main():
    while True:
        op = menu()
        if op == '1': procesar_unidades_por_categoria()
        elif op == '2': procesar_busqueda_precio()
        elif op == '3': procesar_actualizar_precio()
        elif op == '4': procesar_agregar_producto()
        elif op == '5': procesar_eliminar_producto()
        elif op == '6':
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()

