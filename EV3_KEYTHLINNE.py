muestras_lab = []

print("=" * 60)
print("SISTEMA DE TRAZABILIDAD DE MUESTRAS")
print("=" * 60)

continuar = True

while continuar == True:
    
    print("")
    print("MENU PRINCIPAL")
    print("-" * 40)
    print("1. Registrar nueva muestra")
    print("2. Buscar y gestionar muestra")
    print("3. Salir")
    print("-" * 40)
    
    opcion = input("Seleccione una opcion (1-3): ")
    
    if opcion == "1":
        print("")
        print("REGISTRAR NUEVA MUESTRA")
        print("-" * 40)
        
        codigo = input("Ingrese codigo de la muestra (ej: M001): ")
        nombre = input("Ingrese nombre del paciente: ")
        temperatura = float(input("Ingrese temperatura de la muestra ( C): "))
      
        if temperatura < 2 or temperatura > 8:
            estado = "RECHAZADA"
        else:
            estado = "PENDIENTE"

        muestra = codigo + " - " + nombre + " - " + estado

        muestras_lab.append(muestra)
        
        print("")
        print("Muestra registrada correctamente")
        print("Datos: ", muestra)
        print("Total de muestras en el sistema:", len(muestras_lab))

    elif opcion == "2":
        print("")
        print("BUSCAR Y GESTIONAR MUESTRA")
        print("-" * 40)
        
        codigo_buscar = input("Ingrese el codigo de la muestra a buscar: ")
        
        encontrado = False

        for i in range(len(muestras_lab)):
            if codigo_buscar in muestras_lab[i]:
                encontrado = True
                posicion = i
                
                print("")
                print("MUESTRA ENCONTRADA:")
                print("-" * 40)
                print(muestras_lab[i])
                print("-" * 40)
                
                print("1. Actualizar estado")
                print("2. Desechar muestra")
                
                accion = input("Seleccione una accion (1-2): ")
                
                if accion == "1":
                    print("")
                    print("ACTUALIZAR ESTADO")
                    nuevo_estado = input("Ingrese nuevo estado (ej: ANALIZADA): ")

                    partes = muestras_lab[i].split(" - ")
                    muestra_actualizada = partes[0] + " - " + partes[1] + " - " + nuevo_estado
                    muestras_lab[i] = muestra_actualizada
                    
                    print("")
                    print("Estado actualizado correctamente")
                    print("Nuevos datos:", muestras_lab[i])
                
                elif accion == "2":
                    print("")
                    print("DESECHAR MUESTRA")
                    confirmar = input("Esta seguro de eliminar la muestra? (s/n): ")
                    
                    if confirmar == "s" or confirmar == "S":
  
                        eliminada = muestras_lab.pop(i)
                        print("Muestra eliminada correctamente")
                        print("Muestra eliminada:", eliminada)
                    else:
                        print("Operacion cancelada")
                
                else:
                    print("Opcion no valida")
                
                break
        
        if encontrado == False:
            print("")
            print("El codigo", codigo_buscar, "no existe en el sistema")
    
    elif opcion == "3":
        print("")
        print("=" * 60)
        print("Saliendo del sistema...")
        print("=" * 60)
        
        continuar = False
    
    else:
        print("")
        print("Opcion no valida. Intente nuevamente")

print("")
print("PROGRAMA FINALIZADO")