from usuarios_dao import UsuariosDAO

def iniciar():
    while True:
        print("\n" + "="*30)
        print("      SISTEMA CRUD - UPAP")
        print("="*30)
        print("1. Crear Usuario")
        print("2. Ver Lista de Usuarios")
        print("3. Editar Usuario (Update)")
        print("4. Eliminar Usuario (Delete)")
        print("5. Salir")
        print("="*30)
        
        op = input("Elige una opción (1-5): ")

        if op == "1":
            nombre = input("Ingresa el Nombre: ")
            email = input("Ingresa el Email: ")
            UsuariosDAO.crear(nombre, email)
        
        elif op == "2":
            print("\n--- LISTADO DE USUARIOS ---")
            usuarios = UsuariosDAO.listar()
            if not usuarios:
                print("No hay registros en la base de datos.")
            else:
                print("ID | NOMBRE | EMAIL")
                for u in usuarios:
                    print(f"{u[0]} | {u[1]} | {u[2]}")
        
        elif op == "3":
            id_u = input("ID del usuario que deseas editar: ")
            nuevo_nombre = input("Nuevo Nombre: ")
            nuevo_email = input("Nuevo Email: ")
            UsuariosDAO.actualizar(id_u, nuevo_nombre, nuevo_email)
            
        elif op == "4":
            id_u = input("ID del usuario que deseas eliminar: ")
            confirmar = input(f"¿Estás seguro de eliminar el ID {id_u}? (s/n): ")
            if confirmar.lower() == 's':
                UsuariosDAO.eliminar(id_u)
            
        elif op == "5":
            print("Cerrando el sistema... ¡Hasta luego!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    iniciar()