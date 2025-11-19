from datetime import date

class Libro:
    def __init__(self, idlib, titulo, autor, copias=1):
        self.idlib = idlib
        self.titulo = titulo
        self.autor = autor
        self.copias = copias

    def disponible(self):
        return self.copias > 0

    def prestar(self):
        if self.disponible():
            self.copias -= 1
            return True
        return False

    def devolver(self):
        self.copias += 1

    def __str__(self):
        return f"{self.titulo} by {self.autor} (IDLIB:{self.idlib}) - Copias: {self.copias}"

class Usuario:
    def __init__(self, ID_user, nombre):
        self.ID_user = ID_user
        self.nombre = nombre

    def mostrar_info(self):
        return f"Usuario {self.ID_user}: {self.nombre}"

class Estudiante(Usuario):  # Herencia
    def __init__(self, ID_user, nombre, carrera, trimestre):
        super().__init__(ID_user, nombre)
        self.carrera = carrera
        self.trimestre = trimestre

    # Polimorfismo
    def mostrar_info(self):
        return f"Estudiante {self.ID_user}: {self.nombre} - {self.carrera} T{self.trimestre}"

class Prestamo:
    def __init__(self, libro, usuario, fecha_prestamo=None):
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo or date.today()
        self.fecha_devolucion = None

    def devolver(self):
        if self.fecha_devolucion is None:
            self.fecha_devolucion = date.today()
            self.libro.devolver()
            return True
        return False

    def __str__(self):
        return (f"Prestamo: {self.libro.titulo} -> {self.usuario.nombre}, "
                f"Salida: {self.fecha_prestamo}, Devolucion: {self.fecha_devolucion}")

class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.prestamos = []

    def agregar_libro(self, libro):
        if libro.idlib in self.libros:
            self.libros[libro.idlib].copias += libro.copias
        else:
            self.libros[libro.idlib] = libro

    def buscar_libro(self, idlib):
        return self.libros.get(idlib)

    def prestar(self, idlib, usuario):
        libro = self.buscar_libro(idlib)
        if not libro:
            return "Libro no encontrado."
        if not libro.disponible():
            return "No hay copias disponibles."
        if libro.prestar():
            p = Prestamo(libro, usuario)
            self.prestamos.append(p)
            return f"Préstamo exitoso: {libro.titulo} para {usuario.nombre}"
        return "Error al prestar."

    def devolver(self, isbn, usuario):
        for p in self.prestamos:
            if p.libro.idlib == isbn and p.usuario.ID_user == usuario.ID_user and p.fecha_devolucion is None:
                p.devolver()
                return f"Devolución registrada: {p.libro.titulo}"
        return "Préstamo no encontrado."

    def listar_libros(self):
        return "\n".join(str(l) for l in self.libros.values())

if __name__ == "__main__":
    b = Biblioteca()
    b.agregar_libro(Libro("2004", "Scott pilgtim VS the world", "Brayan Lee O'Malley", copias=2))
    b.agregar_libro(Libro("2025", "El Principito", "Saint-Exupéry", copias=1))

    u = Estudiante(1, "Mary", "Programacion", 2)
    print(u.mostrar_info())
    print("Libros disponibles:")
    print(b.listar_libros())

    print(b.prestar("2004", u))
    print(b.prestar("2004", u))
    print(b.prestar("2025", u))
    print("Libros después de préstamos:")
    print(b.listar_libros())

    print(b.devolver("2004", u))
    print(b.devolver("2025", u))
    print("Libros después de devolución:")
    print(b.listar_libros())
