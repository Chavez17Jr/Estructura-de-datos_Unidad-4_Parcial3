from tkinter import *  # Importa todo Tkinter / Imports all Tkinter
from tkinter import messagebox  # Importa cuadros de mensaje / Imports message boxes
import sqlite3  # Importa SQLite para base de datos / Imports SQLite for database
from tkinter import ttk  # Importa widgets avanzados / Imports advanced Tk widgets
import tkinter as tk  # Alias para tkinter / Alias for tkinter
import random  # Para generar códigos aleatorios / For random code generation

def crearBaseDatos():  # Crea las tablas de la BD / Creates database tables
    con = sqlite3.connect("tienda.db")  # Conecta con la BD / Connects to DB
    cursor = con.cursor()  # Crea cursor / Creates cursor
    cursor.execute("""CREATE TABLE IF NOT EXISTS productos(
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                codigo TEXT NOT NULL,
                producto TEXT NOT NULL, 
                precio REAL NOT NULL)""")  # Crea tabla productos / Creates products table
    cursor.execute("""CREATE TABLE IF NOT EXISTS almacen(
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                codigoproducto TEXT NOT NULL,
                stock INTEGER NOT NULL, 
                descripcion TEXT NOT NULL)""")   # Crea tabla almacén / Creates stock table
    con.commit()  # Guarda cambios / Saves changes
    con.close()  # Cierra conexión / Closes connection
class Principal():  # Clase principal de la app / Main application class
    def __init__(self, master):  # Constructor con ventana / Constructor with window
        self.ven = master  # Guarda ventana / Stores window
        self.ven.title('Practica 3 Parcial 3')  # Título de ventana / Window title
        self.ven.geometry("550x400")  # Tamaño inicial / Initial size
        ancho = 550  # Ancho ventana / Window width
        alto = 400  # Alto ventana / Window height
        ventana_alto = self.ven.winfo_screenwidth()  # Obtiene ancho pantalla / Gets screen width
        ventana_ancho = self.ven.winfo_screenheight()  # Obtiene alto pantalla / Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Centra X / Centers X
        y = (ventana_ancho // 2) - (alto // 2)  # Centra Y / Centers Y
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Ajusta posición final / Sets final position
        self.index = -1  # Índice para tabla / Selected row index
    def inicio(self):  # Configura interfaz / Builds UI
        self.us=Label(self.ven, text=f"CRUD DE PRODUCTOS")  # Texto título / Title text
        self.us.place(x=50,y=5)  # Posición / Position
        Label(self.ven, text="Producto").place(y=30,x=10)  # Etiqueta producto / Product label
        self.producto = Entry(self.ven)  # Entrada producto / Product entry
        self.producto.place(y=50,x=10)
        Label(self.ven, text="Descripcion").place(y=30,x=150)  # Etiqueta descripción / Description label
        self.descripcion = Entry(self.ven)  # Entrada descripción / Description entry
        self.descripcion.place(y=50,x=150)
        Label(self.ven, text="Precio").place(y=30,x=290)  # Etiqueta precio / Price label
        self.precio = Entry(self.ven)  # Entrada precio / Price entry
        self.precio.place(y=50,x=290)
        Label(self.ven, text="Cantidad").place(y=30,x=420)  # Etiqueta cantidad / Quantity label
        self.cantidad = Entry(self.ven)  # Entrada cantidad / Quantity entry
        self.cantidad.place(y=50,x=420)
        columnas = ("ID","CODIGO","PRODUCTO","PRECIO","DESCRIPCION","STOCK")  # Encabezados tabla / Table headers
        self.tabla = ttk.Treeview(self.ven, columns= columnas, show="headings")  # Crea tabla / Creates table
        self.tabla.place(x=10, y=100, width=480,height=190)
        for col in columnas:  # Configura columnas / Config columns
            self.tabla.heading(col,text=col)  # Título / Header
            self.tabla.column(col, anchor="center", width=30)  # Alineación / Alignment
        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)  # Scroll Y / Vertical scroll
        scrollx = ttk.Scrollbar(self.ven, orient="horizontal", command=self.tabla.xview)  # Scroll X / Horizontal scroll
        scrolly.place(x=480,y=90,height=200)
        scrollx.place(x=10,y=280, width=470)
        self.agregar = Button(self.ven, text="Agregar", width=10, state="normal", command=self.agregarproducto)  # Botón agregar / Add button
        self.agregar.place(x=30,y=320)
        self.modificar = Button(self.ven, text="Modificar", width=10, state="disabled", command=self.modificarproducto)  # Botón modificar / Edit button
        self.modificar.place(x=120,y=320)
        self.eliminar = Button(self.ven, text="Eliminar", width=10, state="disabled", command=self.eliminarproducto)  # Botón eliminar / Delete button
        self.eliminar.place(x=210,y=320)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionfila)  # Evento seleccionar fila / Row select event
        self.mostrarDatos()  # Carga datos / Loads data
    def modificarproducto(self):  # Modifica producto seleccionado / Modifies selected product
        try:
            self.index = self.tabla.selection()[0]  # Obtiene fila seleccionada / Gets selected row
        except:
            return
        valores = self.tabla.item(self.index,"values")  # Obtiene valores / Gets row values
        id = valores[0]  # ID producto / Product ID
        pro = self.producto.get()  # Producto / Product
        pre = self.precio.get()  # Precio / Price
        des = self.descripcion.get()  # Descripción / Description
        can = self.cantidad.get()  # Cantidad / Quantity
        if len(pro) != 0 and len(pre) != 0 and len(des)!= 0 and len(can)!= 0:  # Verifica campos / Checks fields
            codigo = pro[:2].upper() + str(random.randint(0,100)) + des[0].upper()  # Genera código nuevo / Generates code
            con = sqlite3.connect("tienda.db")  # Conecta BD / Connects DB
            cursor = con.cursor()
            cursor.execute("UPDATE productos SET codigo=?, producto=?, precio=? WHERE id=?",(codigo,pro,pre,id))  # Actualiza tabla productos / Updates products
            cursor.execute("UPDATE almacen SET codigoproducto=?, stock=?, descripcion=? WHERE id=?",(codigo,can,des,id))  # Actualiza almacén / Updates stock
            con.commit()
            con.close()
            self.limpiarcajas()  # Limpia entradas / Clears inputs
            self.actulizartable()  # Actualiza tabla / Refresh table
            self.agregar.config(state="normal")
            self.modificar.config(state="disabled")
            self.eliminar.config(state="disabled")
        else:
            messagebox.showinfo("Erro","Faltan datos")  # Error de datos incompletos / Missing data error
    def eliminarproducto(self):  # Elimina producto seleccionado / Deletes selected product
        try:
            self.index = self.tabla.selection()[0]
        except:
            return
        valores = self.tabla.item(self.index,"values")
        id = valores[0]
        con = sqlite3.connect("tienda.db")
        cursor = con.cursor()
        cursor.execute("DELETE FROM productos WHERE id=?",(id))  # Elimina en productos / Deletes from products
        cursor.execute("DELETE FROM almacen WHERE id=?",(id))  # Elimina en almacén / Deletes from stock
        con.commit()
        con.close()
        self.actulizartable()
        self.limpiarcajas()
        self.agregar.config(state="normal")
        self.modificar.config(state="disabled")
        self.eliminar.config(state="disabled")
    def seleccionfila(self, event):  # Evento selección / Row selection event
        self.limpiarcajas()
        try:
            self.index = self.tabla.selection()[0]
        except:
            return
        valores = self.tabla.item(self.index,"values")
        self.producto.insert(0,valores[2])  # Llena campos / Fills fields
        self.precio.insert(0,valores[3])
        self.descripcion.insert(0,valores[4])
        self.cantidad.insert(0,valores[5])
        self.agregar.config(state="disabled")
        self.modificar.config(state="normal")
        self.eliminar.config(state="normal")
    def mostrarDatos(self):  # Muestra datos en tabla / Displays table data
        con = sqlite3.connect("tienda.db")
        cursor = con.cursor()
        cursor.execute("""
            SELECT productos.id,
                    productos.codigo,
                    productos.producto,
                    productos.precio,
                    almacen.descripcion,
                    almacen.stock
            FROM productos
            INNER JOIN almacen
            ON productos.codigo = almacen.codigoproducto
        """)  # Consulta combinada / Joined query
        for i in cursor.fetchall():  # Inserta filas / Inserts rows
            self.tabla.insert("",END,values=i)
        con.commit()
        con.close()
    def verificar(self):  # Verifica existencia del producto / Verifies if product exists
        p = self.producto.get()
        d = self.descripcion.get()
        pr = self.precio.get()
        s = self.cantidad.get()
        if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:  # Verifica entradas / Checks inputs
            con = sqlite3.connect("tienda.db")
            cursor = con.cursor()
            cursor.execute("""
                SELECT productos.*, almacen.*
                FROM productos
                JOIN almacen ON productos.codigo = almacen.codigoproducto
                WHERE productos.producto = ? AND almacen.descripcion = ?
            """, (p, d))  # Busca coincidencia exacta / Searches exact match
            resultado = cursor.fetchone()
            con.commit()
            cursor.close()
            if not resultado:  # Si no existe / If not found
                return False
            else:
                return resultado[0]  # Retorna ID / Returns ID
    def agregarproducto(self):  # Agrega o actualiza producto / Add or update product
        if self.verificar():  # Si existe / If exists
            id = self.verificar()
            p = self.producto.get()
            d = self.descripcion.get()
            pr = self.precio.get()
            s = self.cantidad.get()
            if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:
                con = sqlite3.connect("tienda.db")
                cursor = con.cursor()
                cursor.execute("UPDATE productos SET precio=? WHERE producto=?",(pr,p))  # Actualiza precio / Updates price
                cursor.execute("UPDATE almacen SET stock=? WHERE descripcion=?",(s,d))  # Actualiza stock / Updates stock
                con.commit()
                con.close()
                self.limpiarcajas()
                self.actulizartable()
        else:
            prf = 0.0
            st = 0
            p = self.producto.get()
            d = self.descripcion.get()
            pr = self.precio.get()
            s = self.cantidad.get()
            if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:
                prf = float(pr)
                st = int(s)
                codigo = p[:2].upper() + str(random.randint(0,100)) + d[0].upper()  # Genera código / Generates code
                con = sqlite3.connect("tienda.db")
                cursor = con.cursor()
                cursor.execute("INSERT INTO productos (codigo,producto,precio) VALUES (?,?,?)",(codigo, p,prf))  # Inserta producto / Inserts product
                cursor.execute("INSERT INTO almacen (codigoproducto,descripcion,stock) VALUES (?,?,?)",(codigo,d,st))  # Inserta stock / Inserts stock
                con.commit()
                con.close()
                self.actulizartable()
                self.limpiarcajas()
            else:
                messagebox.showerror("ERROR","Faltan datos")  # Error datos incompletos / Missing data
    def limpiarcajas(self):  # Limpia campos / Clears input fields
        self.producto.delete(0,END)
        self.precio.delete(0,END)
        self.descripcion.delete(0,END)
        self.cantidad.delete(0,END)
    def actulizartable(self):  # Actualiza tabla / Refreshes table
        for i in self.tabla.get_children():
                self.tabla.delete(i)
        self.mostrarDatos()
if __name__=='__main__':  # Inicio del programa / Program start
    crearBaseDatos()  # Crea BD si no existe / Creates DB if not exists
    master = Tk()  # Crea ventana Tk / Creates Tk window
    app = Principal(master)  # Instancia clase principal / Creates main app
    app.inicio()  # Inicia interfaz / Starts UI
    master.mainloop()  # Inicia loop Tkinter / Starts Tkinter loop