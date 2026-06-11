biblioteca={}

def agregar_libro():
    nombre=input("Ingrese nombre del libro: ")
    libro=[]    
    categoria=input("Ingrese categoria del libro: ")
    while True:
        try:
            cantidad=int(input("Ingrese cantidad del libro: "))
            break
        except ValueError:
            print("Error, solo puede ser un numero entero")
    libro.append(cantidad)
    libro.append(categoria)
    libro.append([])
    biblioteca[nombre]=libro
    
def buscar_libro():
    buscaLibro=input("Que libro busca: ")
    if buscaLibro in biblioteca:
        if biblioteca[buscaLibro][2]:
            print(f" Libro: {buscaLibro} \n Cantidad: {biblioteca[buscaLibro][0]} \n Categoria: {biblioteca[buscaLibro][1]}\n Calificaciones: {biblioteca[buscaLibro][2]}")
        else:
            print(f" Libro: {buscaLibro} \n Cantidad: {biblioteca[buscaLibro][0]} \n Categoria: {biblioteca[buscaLibro][1]}\n Calificaciones: Aun no tiene calificaciones")
    else:
        print("libro no encontrado")
        
def mostrar_libros():
    if libro in biblioteca:
        print(" --------------------")
        for libro in biblioteca:
            print(f"| Libro: {libro}      |\n -------------------- \n| Cantidad: {biblioteca[libro][0]}       |\n --------------------\n| Categoria: {biblioteca[libro][1]}  |\n")
            print(" --------------------")
    else:
        print("Aun no hay libros agregados.")    
def calificar_libro():
    calificaLibro=input("Que libro quiere calificar: ")
    if calificaLibro in biblioteca:
        while True:
            try:                
                nota=int(input(f"Que nota le pone a {calificaLibro}: "))
                break
            except ValueError:
                print("Error, nota no valida")
        biblioteca[calificaLibro][2].append(nota)
    else:
        print("El libro no esta")
        
def mostrar_promedio_libro():
    calificacionLibro=input("Que libro quiere ver el promedio: ")
    promedio=sum(biblioteca[calificacionLibro][2])/len(biblioteca[calificacionLibro][2])
    print(f"El promedio de calificacion del libro es {promedio}")
    
def mejor_libro_evaluado():
    mejorLibro=0
    nombreMejorLibro=""
    for libro in biblioteca:
        if biblioteca[libro][2]:
            promedio=sum(biblioteca[libro][2])/len(biblioteca[libro][2])
        else:
            continue
        if mejorLibro<promedio:
            mejorLibro=promedio
            nombreMejorLibro=libro
    print(f"El Libro mejor evaluado es {nombreMejorLibro} con un promedio de : {mejorLibro}")
    
def eliminar_libro():
    eliminarLibro=input("Que libro desea eliminar: ")
    if eliminarLibro in biblioteca:
        seguro=input(f"Seguro que desea eliminar : '{eliminarLibro}' si/no : ")
        if seguro=="si":
            del biblioteca[eliminarLibro]
            print("Libro eliminado")
        else:
            return
    else:
        print("Libro no encontrado.")    
    