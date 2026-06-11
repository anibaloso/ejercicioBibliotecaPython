import funciones as fn
while True:
    # menu de la biblioteca
    print("--------- Menu ----------")

    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Mostrar libros")
    print("4. Calificar libro")
    print("5. Mostrar promedio de un libro")
    print("6. Libro mejor evaluado")
    print("7. Eliminar libro")
    print("8. Salir")
    while True:
        try:
            op=int(input("Elija una opcion 1-8: "))
            break
        except ValueError:
            print("Error, opcion no valida")
    if op==1:
        fn.agregar_libro()
        
    elif op==2:
        print("2. Buscar libro")
        fn.buscar_libro()

    elif op==3:
        print("3. Mostrar libros")
        fn.mostrar_libros()
        
    elif op==4:
        print("4. Calificar libro")
        fn.calificar_libro()

    elif op==5:
        print("5. Mostrar promedio de un libro")
        fn.mostrar_promedio_libro()
        
    elif op==6:
        print("6. Libro mejor evaluado")
        fn.mejor_libro_evaluado()
    elif op==7:
        print("7. Eliminar libro")
        fn.eliminar_libro()
    elif op==8:
        print("8. Salir")
        break

    else:
        print("Debe ingresar una opcion valida ")






