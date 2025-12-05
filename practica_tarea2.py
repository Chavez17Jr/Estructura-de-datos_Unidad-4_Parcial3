# Hacer un programa que guarde en una base de datos una clasificacion de animales,
# si son perros voy a guardar nombre edad y raza, si son gatos solo puede guardar 
# nombre y edad, y si es ave, solo nombre edad y tipo de ave.

# PERROS: nombre edad y raza
# GATOS: nombre y edad
# AVES: nombre edad y tipo de ave

from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import tkinter as tk

def crearBaseDatos():
    con = sqlite3.connect("animales.db")
    cursor = con.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS animales(
                    animal TEXT NOT NULL,
                    nombre TEXT NOT NULL,
                    edad INT NOT NULL,
                    raza TEXT,
                    tipo_ave TEXT)""")
    con.commit()
    con.close()

class Principal():
    def __init__(self, master):
        self.ven = master
        ancho = 500
        alto = 500
        self.ven.title("Practica 2 Individual")
        ventana_alto = self.ven.winfo_screenmmwidth()
        ventana_ancho = self.ven.winfo_screenmmheight()
        x = (ventana_alto // 2) - (ancho // 2)
        y = (ventana_ancho // 2) - (alto // 2)
        self.ven.geometry(f"{ancho}x{alto}+{x+500}+{y+250}")

    def inicio(self):
        
        # Cajas de texto
        self.nombre = Entry(self.ven)
        self.nombre.place(x=100, y=50)
        self.edad = Entry(self.ven)
        self.edad.place(x=100, y=100)
        self.raza = Entry(self.ven)
        self.raza.place(x=250, y=50)
        self.tipo_ave = Entry(self.ven)
        self.tipo_ave.place(x=250, y=100)
        
        # Labels
        Label(self.ven, text=" Nombre ").place(x=105,y=30)
        Label(self.ven, text=" Edad ").place(x=105,y=80)
        Label(self.ven, text=" Raza ").place(x=255,y=30)
        Label(self.ven, text=" Tipo ").place(x=255,y=80)
        Label(self.ven, text="Animal:", font=("TkDefaultFont", 10, "bold")).place(x=25, y=15)
        
        # RadioButton
        self.animal = StringVar(value='Perro')
        Radiobutton(self.ven,text='Perro',variable=self.animal, value='Perro', command=self.verificarAnimal).place(x=20, y=40)
        Radiobutton(self.ven,text='Gato',variable=self.animal, value='Gato', command=self.verificarAnimal).place(x=20, y=70)
        Radiobutton(self.ven,text='Ave',variable=self.animal, value='Ave', command=self.verificarAnimal).place(x=20, y=100)
        
        # Botones
        self.agregarBtn = Button(self.ven, text="Agregar", command=self.agregar)
        self.agregarBtn.place(x=390, y=30, width=90)
        self.agregarBtn = Button(self.ven, text="Eliminar", command=self.eliminar)
        self.agregarBtn.place(x=390, y=60, width=90)
        self.agregarBtn = Button(self.ven, text="Salir", command=self.salir)
        self.agregarBtn.place(x=390, y=90, width=90)
        
        # Ajustes finales
        self.verificarAnimal()
        
        # Tabla (Base de datos)
        columnas = ("Animal","Nombre","Edad","Raza","Tipo de Ave")
        self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")
        self.tabla.place(x=20, y=140, width=450, heigh=370)
        for col in columnas:
            self.tabla.heading(col,text=col)
            self.tabla.column(col, anchor="center", width=30)
        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)
        scrolly.place(x=470, y=140, height=370, width=20)
        self.mostrartable()

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showerror("Error", "No has seleccionado ninguna fila.")
            return
        valores = self.tabla.item(seleccion, "values")
        nombre = valores[1]
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("DELETE FROM animales WHERE nombre = ?", (nombre,))
        con.commit()
        con.close()
        self.tabla.delete(seleccion)
        messagebox.showinfo("Éxito", "Registro eliminado correctamente.")

    def actualizar(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("SELECT animal, nombre, edad, raza, tipo_ave FROM animales")
        registros = cursor.fetchall()
        con.close()
        for fila in registros:
            self.tabla.insert("", "end", values=fila)


    def salir(self):
        self.ven.destroy()

    def mostrartable(self):
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM animales")
        for i in cursor.fetchall():
            self.tabla.insert("",END,values=i)
        con.close()

    def verificarAnimal(self):
        if self.animal.get() == 'Perro':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="normal")
            self.tipo_ave.config(state="disable")
        elif self.animal.get() == 'Gato':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="disable")
            self.tipo_ave.config(state="disable")
        elif self.animal.get() == 'Ave':
            self.limpiarEntry()
            self.nombre.config(state="normal")
            self.edad.config(state="normal")
            self.raza.config(state="disable")
            self.tipo_ave.config(state="normal")

    def insertarAnimal(self, animal, nombre, edad, raza, tipo_ave):
        con = sqlite3.connect("animales.db")
        cursor = con.cursor()
        cursor.execute("""
            INSERT INTO animales (animal, nombre, edad, raza, tipo_ave)
            VALUES (?, ?, ?, ?, ?)""", (animal, nombre, edad, raza, tipo_ave))
        con.commit()
        con.close()
        self.actualizar()


    def agregar(self):
        if self.animal.get() == 'Perro':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = self.raza.get()
            tipo_avee = "x"
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()
        elif self.animal.get() == 'Gato':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = "x"
            tipo_avee = "x"
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()
        elif self.animal.get() == 'Ave':
            animall = self.animal.get()
            nombree = self.nombre.get()
            edadd = self.edad.get()
            razaa = "x"
            tipo_avee = self.tipo_ave.get()
            self.insertarAnimal(animall, nombree, edadd, razaa, tipo_avee)
            self.limpiarEntry()

    def limpiarEntry(self):
        self.nombre.delete(0,END)
        self.edad.delete(0,END)
        self.raza.delete(0,END)
        self.tipo_ave.delete(0,END)

if __name__ == "__main__":
    crearBaseDatos()
    master = Tk()
    app = Principal(master)
    app.inicio()
    master.mainloop()