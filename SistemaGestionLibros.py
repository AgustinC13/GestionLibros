# Clase Libro
class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True
        self.prestado_a = None

    def prestar(self, miembro):
        if self.disponible:
            self.disponible = False
            self.prestado_a = miembro
            return True
        return False

    def devolver(self):
        self.disponible = True
        self.prestado_a = None


# Clase Miembro
class Miembro:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.libros_prestados = []

    def tomar_prestado(self, libro):
        if libro.prestar(self):
            self.libros_prestados.append(libro)
            print(f"\n{self.nombre} tomó prestado '{libro.titulo}'")
        else:
            print("\nEl libro no está disponible.")

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            libro.devolver()
            self.libros_prestados.remove(libro)
            print(f"\n{self.nombre} devolvió '{libro.titulo}'")
        else:
            print("\nEse libro no pertenece al miembro.")


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = []
        self.miembros = []

    # Registrar libro
    def agregar_libro(self):
        titulo = input("Ingrese el título del libro: ")
        autor = input("Ingrese el autor: ")
        isbn = input("Ingrese el ISBN: ")

        libro = Libro(titulo, autor, isbn)
        self.libros.append(libro)

        print("\nLibro agregado correctamente.")

    # Registrar miembro
    def agregar_miembro(self):
        nombre = input("Ingrese el nombre del miembro: ")
        dni = input("Ingrese el DNI: ")

        miembro = Miembro(nombre, dni)
        self.miembros.append(miembro)

        print("\nMiembro agregado correctamente.")

    # Mostrar libros
    def mostrar_libros(self):
        print("\n--- LISTA DE LIBROS ---")

        if not self.libros:
            print("No hay libros registrados.")
            return

        for i, libro in enumerate(self.libros):
            estado = "Disponible"

            if not libro.disponible:
                estado = f"Prestado a {libro.prestado_a.nombre}"

            print(f"{i} - {libro.titulo} | {libro.autor} | {estado}")

    # Mostrar miembros
    def mostrar_miembros(self):
        print("\n--- LISTA DE MIEMBROS ---")

        if not self.miembros:
            print("No hay miembros registrados.")
            return

        for i, miembro in enumerate(self.miembros):
            print(f"\n{i} - {miembro.nombre} | DNI: {miembro.dni}")

            if miembro.libros_prestados:
                print("Libros prestados:")

                for libro in miembro.libros_prestados:
                    print(f"- {libro.titulo}")
            else:
                print("No tiene libros prestados.")

    # Prestar libro
    def prestar_libro(self):
        self.mostrar_libros()

        if not self.libros:
            return

        indice_libro = int(input("\nSeleccione el número del libro: "))

        self.mostrar_miembros()

        if not self.miembros:
            return

        indice_miembro = int(input("\nSeleccione el número del miembro: "))

        libro = self.libros[indice_libro]
        miembro = self.miembros[indice_miembro]

        miembro.tomar_prestado(libro)

    # Devolver libro
    def devolver_libro(self):
        self.mostrar_miembros()

        if not self.miembros:
            return

        indice_miembro = int(input("\nSeleccione el número del miembro: "))

        miembro = self.miembros[indice_miembro]

        if not miembro.libros_prestados:
            print("\nEl miembro no tiene libros prestados.")
            return

        print("\nLibros prestados:")

        for i, libro in enumerate(miembro.libros_prestados):
            print(f"{i} - {libro.titulo}")

        indice_libro = int(input("\nSeleccione el libro a devolver: "))

        libro = miembro.libros_prestados[indice_libro]

        miembro.devolver_libro(libro)


# Programa principal
biblioteca = Biblioteca()

while True:
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1. Agregar libro")
    print("2. Agregar miembro")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Mostrar libros")
    print("6. Mostrar miembros")
    print("7. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        biblioteca.agregar_libro()

    elif opcion == "2":
        biblioteca.agregar_miembro()

    elif opcion == "3":
        biblioteca.prestar_libro()

    elif opcion == "4":
        biblioteca.devolver_libro()

    elif opcion == "5":
        biblioteca.mostrar_libros()

    elif opcion == "6":
        biblioteca.mostrar_miembros()

    elif opcion == "7":
        print("\nSaliendo del sistema...")
        break

    else:
        print("\nOpción inválida.")