import tkinter 

ventana = tkinter.Tk()
ventana.geometry("800x600") 

nombre=tkinter.Entry(ventana)
nombre.pack()
apellido=tkinter.Entry(ventana)
apellido.pack()
edad=tkinter.Entry(ventana)
edad.pack
correo=tkinter.Entry(ventana)
correo.pack

def guardar():
    nombre.get()
    apellido.get()
    edad.get()
    correo.get


botong=tkinter.Button(ventana, text="Guardar", command=guardar)
botong.pack()

ventana.mainloop()