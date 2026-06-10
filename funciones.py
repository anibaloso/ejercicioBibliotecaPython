biblioteca={}

def agregar_libro():
    nombre=input("Ingrese nombre del libro: ")
    libro=[]    
    categoria=input("Ingrese categoria del libro: ")
    cantidad=input("Ingrese cantidad del libro: ")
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
    for libro in biblioteca:
        print(f" Libro: {libro} \n Cantidad: {biblioteca[libro][0]} \n Categoria: {biblioteca[libro][1]}\n")
        
def calificar_libro():
    calificaLibro=input("Que libro quiere calificar: ")
    if calificaLibro in biblioteca:
        nota=int(input(f"Que nota le pone a {calificaLibro}: "))
        biblioteca[calificaLibro][2].append(nota)
    else:
        print("El libro no esta")
        
def mostrar_promedio_libro():
    calificacionLibro=input("Que libro quiere ver el promedio: ")
    promedio=sum(biblioteca[calificacionLibro][2])/len(biblioteca[calificacionLibro][2])
    print(f"El promedio de calificacion del libro es {promedio}")