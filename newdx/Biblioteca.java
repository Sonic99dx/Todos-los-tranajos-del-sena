import java.util.*;

class Libro {
    String idlib, titulo, autor;
    int copias;
    public Libro(String idlib, String titulo, String autor, int copias) {
        this.idlib = idlib; this.titulo = titulo; this.autor = autor; this.copias = copias;
    }
    boolean disponible() { return copias > 0; }
    boolean prestar() {
        if (disponible()) { copias--; return true; }
        return false;
    }
    void devolver() { copias++; }
    public String toString() { return titulo + " by " + autor + " (IDLIB:" + idlib + ") - Copias: " + copias; }
}

class Usuario {
    int ID_user; String nombre;
    public Usuario(int ID_user, String nombre) { this.ID_user = ID_user; this.nombre = nombre; }
    String mostrarInfo() { return "Usuario " + ID_user + ": " + nombre; }
}

class Estudiante extends Usuario {
    String carrera; int trimestre;
    public Estudiante(int ID_user, String nombre, String carrera, int trimestre) {
        super(ID_user, nombre); this.carrera = carrera; this.trimestre = trimestre;
    }
    @Override
    String mostrarInfo() { return "Estudiante " + ID_user + ": " + nombre + " - " + carrera + " T" + trimestre; }
}

class Prestamo {
    Libro libro; Usuario usuario; Date fechaP; Date fechaD;
    public Prestamo(Libro libro, Usuario usuario) { this.libro = libro; this.usuario = usuario; fechaP = new Date(); }
    boolean devolver() {
        if (fechaD == null) { fechaD = new Date(); libro.devolver(); return true; }
        return false;
    }
    public String toString(){ return "Prestamo: " + libro.titulo + " -> " + usuario.nombre; }
}

public class Biblioteca {
    Map<String, Libro> libros = new HashMap<>();
    List<Prestamo> prestamos = new ArrayList<>();

    void agregarLibro(Libro l) {
        if (libros.containsKey(l.idlib)) libros.get(l.idlib).copias += l.copias;
        else libros.put(l.idlib, l);
    }
    String prestar(String idlib, Usuario u) {
        Libro l = libros.get(idlib);
        if (l == null) return "Libro no encontrado.";
        if (!l.disponible()) return "No hay copias disponibles.";
        if (l.prestar()) { Prestamo p = new Prestamo(l, u); prestamos.add(p); return "Préstamo exitoso: " + l.titulo; }
        return "Error.";
    }
    String devolver(String idlib, Usuario u) {
        for (Prestamo p : prestamos) {
            if (p.libro.idlib.equals(idlib) && p.usuario.ID_user == u.ID_user && p.fechaD == null) {
                p.devolver(); return "Devolución registrada: " + p.libro.titulo;
            }
        }
        return "Prestamo no encontrado";
    }

    public static void main(String[] args) {
        Biblioteca b = new Biblioteca();
        b.agregarLibro(new Libro("2004","Scott pilgrim VS the world","Brayan Lee O'malley",2));
        Estudiante a = new Estudiante(1,"Isaac","Programacion",2);
        System.out.println(a.mostrarInfo());
        System.out.println(b.prestar("2004", a));
        System.out.println(b.prestar("2004", a));
        System.out.println(b.prestar("2004", a));
        System.out.println(b.devolver("2004", a));
    }
}
