'''Hacer un programa que eun una base de datos guarde el nombre y 3 calificaciones de un alumno,
el programa va a permitir agregar alumnos y sus calificaciones y eliminarlos, por lo tanto tiene que tener una 
tabla para ver los datos.'''

from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import tkinter as tk

def crearBaseDatos():
    con = sqlite3.connect("calificaciones.db")
    cursor = con.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS Calificaciones(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    alumno TEXT NOT NULL, calificacion INT NOT NULL)""")

    cursor.execute("SELECT * FROM calificaciones")
    if not cursor.fetchall():
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Abraham","90"))
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Carlos","70"))
        cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",("Oscar","100"))
    con.commit()
    con.close()

class Principal():
    def __init__(self, master):
        self.ven = master
        self.menus = tk.Menu(self.ven)
        self.ven.config(menu=self.menus)
        self.inicio()
        ancho = 500
        alto = 500
        self.ven.title("Practica independiente")
        ventana_alto = self.ven.winfo_screenmmwidth()
        ventana_ancho = self.ven.winfo_screenmmheight()
        x = (ventana_alto // 2) - (ancho // 2)
        y = (ventana_ancho // 2) - (alto // 2)
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")
        self.archivo = tk.Menu(self.menus,tearoff = 0)
        self.archivo.add_command(label="Agregar", command=self.agregar)
        self.archivo.add_command(label="Eliminar", command=self.eliminar)
        self.archivo.add_command(label="Salir", command = self.salir)
        self.menus.add_cascade(label="Archivo", menu = self.archivo)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionFila)

    def inicio(self):
            self.alumno = Entry(self.ven)
            self.alumno.place(x=20, y=30)
            Label(self.ven, text="Alumno").place(x=20,y=10)
            self.calificacion = Entry(self.ven)
            self.calificacion.place(x=20, y=70)
            Label(self.ven, text="Calificacion").place(x=20,y=50)
            columnas = ("ID","Alumno","Calificacion")
            self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")
            self.tabla.place(x=20, y=110, width=450, heigh=370)
            for col in columnas:
                self.tabla.heading(col,text=col)
                self.tabla.column(col, anchor="center", width=30)
            scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)
            scrolly.place(x=470, y=110, height=370, width=20)
            self.mostrartable()

    def salir(self):
        self.ven.destroy()

    def seleccionFila(self, event):
        try:
            index = self.tabla.selection()[0]
            valores = self.tabla.item(index,"values")
            self.alumno.delete(0,END)
            self.calificacion.delete(0,END)
            self.alumno.insert(0,valores[1])
            self.calificacion.insert(0,valores[2])
        except:
            messagebox.showerror("Error","Selecciona una fila")

    def mostrartable(self):
        con = sqlite3.connect("calificaciones.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM calificaciones")
        for i in cursor.fetchall():
            self.tabla.insert("",END,values=i)
        con.close()

    def agregar(self):
        if len(self.alumno.get()) != 0 and len(self.calificacion.get()) != 0:
            con = sqlite3.connect("calificaciones.db")
            cursor = con.cursor()
            cursor.execute("INSERT INTO calificaciones (alumno,calificacion) VALUES (?,?)",(self.alumno.get(),self.calificacion.get()))
            con.commit()
            con.close()
            self.actualizarTabla()
        else:
            messagebox.showerror("Error","Faltan datos")

    def eliminar(self):
        try:
            index = self.tabla.selection()[0]
            valores = self.tabla.item(index,"values")
            id = valores[0]
            con = sqlite3.connect("calificaciones.db")
            cursor = con.cursor()
            cursor.execute("DELETE FROM calificaciones WHERE id=?",(id))
            con.commit()
            con.close()
            self.actualizarTabla()
        except:
            messagebox.showerror("Error","Selecciona una fila")

    def actualizarTabla(self):
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        self.mostrartable()

if __name__ == "__main__":
    crearBaseDatos()
    master = Tk()
    app = Principal(master)
    app.inicio()
    master.mainloop()