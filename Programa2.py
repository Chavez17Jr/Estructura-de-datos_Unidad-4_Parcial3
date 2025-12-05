from tkinter import *                  # Importa todos los elementos de tkinter / Imports all tkinter elements
from tkinter import messagebox         # Para mensajes emergentes / For pop-up messages
from tkinter import ttk                # Para widgets avanzados (Treeview) / For advanced widgets (Treeview)
import tkinter as tk                   # Importa tkinter con alias / Imports tkinter with alias
import sqlite3                         # Para manejar base de datos SQLite / For SQLite database handling
def crearBaseDatos():
    con = sqlite3.connect("Usuarios.db")   # Conecta o crea la base de datos / Connects or creates the database
    cursor = con.cursor()                  # Crea cursor para ejecutar SQL / Creates cursor to execute SQL
    cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL,password TEXT NOT NULL)""")
    # Crea la tabla si no existe / Creates table if it doesn't exist
    cursor.execute("SELECT * FROM usuarios WHERE usuario='admin'")  # Verifica si el usuario admin ya existe / Checks if admin user exists
    if not cursor.fetchone():              # Si no existe / If it does not exist
        cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",("admin","12345"))
        # Inserta usuario admin por defecto / Inserts default admin user
    con.commit()                           # Guarda cambios / Saves changes
    con.close()                            # Cierra conexión / Closes connection
class Ventana():
    def __init__(self,master):
        self.ven = master                  # Guarda ventana principal / Stores main window
        self.ven.title('Programa 2')       # Título de la ventana / Window title
        ancho = 250                        # Ancho ventana / Window width
        alto = 200                         # Alto ventana / Window height
        ventana_ancho = self.ven.winfo_screenwidth()   # Ancho pantalla / Screen width
        ventana_alto = self.ven.winfo_screenheight()    # Alto pantalla / Screen height
        x = (ventana_ancho // 2) - (ancho // 2)         # Posición centrada X / Centered X position
        y = (ventana_alto // 2) - (alto // 2)           # Posición centrada Y / Centered Y position
        self.ven.geometry(f'{ancho}x{alto}+{x}+{y}')    # Coloca ventana / Positions window
    def Inicio(self):
        Label(self.ven,text='Usuario').place(x=50,y=20)  # Etiqueta usuario / Username label
        self.n1 = Entry(self.ven)                       # Caja de texto usuario / Username entry
        self.n1.place(x=50,y=50)                        # Posición / Position
        Label(self.ven,text='Password').place(x=50,y=75) # Etiqueta password / Password label
        self.n2 = Entry(self.ven, show="*")              # Caja de texto oculta / Hidden password entry
        self.n2.place(x=50,y=100)                        # Posición / Position
        Button(self.ven,text='Validar',command=self.Enviar,width=10,fg='green').place(x=30,y=140)
        # Botón validar / Validate button
        Button(self.ven,text='Cerrar',command=self.Cerrar,width=10,fg='red').place(x=150,y=140) # Botón cerrar / Close button
    def Enviar(self):
        u = self.n1.get()       # Obtiene usuario / Gets username
        p = self.n2.get()       # Obtiene password / Gets password
        con = sqlite3.connect("Usuarios.db")   # Conecta BD / Connects database
        cursor = con.cursor()                  # Cursor SQL / SQL cursor
        cursor.execute("SELECT * FROM usuarios WHERE usuario=? and password=?", (u,p))
        resultado = cursor.fetchone()          # Obtiene resultado / Gets result
        con.close()                            # Cierra BD / Closes DB
        if resultado:                           # Si usuario existe / If user exists
            self.n1.delete(0,END)               # Limpia entrada usuario / Clear username entry
            self.n2.delete(0,END)               # Limpia entrada password / Clear password entry
            self.ven.withdraw()                 # Oculta ventana login / Hide login window
            otra = Toplevel(self.ven)           # Nueva ventana / New window
            Ventanados(otra,self.ven,u)         # Abre ventana secundaria / Opens second window
        else:
            messagebox.showerror('Error','Datos incorrectos')  # Error / Error
            self.n1.delete(0,END)               # Limpia / Clear
            self.n2.delete(0,END)               # Limpia / Clear
    def Cerrar(self):
        self.ven.destroy()                      # Cierra aplicación / Closes app
class Ventanados():
    def __init__(self,master,ven,u):
        self.ven = ven                          # Guarda ventana anterior / Stores previous window
        self.usuario = u                        # Guarda usuario actual / Stores current user
        self.dos = master                       # Ventana secundaria / Secondary window
        self.dos.title('Programa 2')            # Título / Title
        ancho = 500                             # Ancho / Width
        alto = 320                              # Alto / Height
        ventana_ancho = self.dos.winfo_screenwidth()   # Ancho pantalla / Screen width
        ventana_alto = self.dos.winfo_screenheight()    # Alto pantalla / Screen height
        x = (ventana_ancho // 2) - (ancho // 2)         # Centrar X / Center X
        y = (ventana_alto // 2) - (alto // 2)           # Centrar Y / Center Y
        self.dos.geometry(f'{ancho}x{alto}+{x}+{y}')    # Coloca ventana / Place window
        Button(self.dos,text='Regresar',command=self.Regresar,width=10).place(x=150,y=140) # Botón regresar / Back button
        self.us = Label(self.dos,text=f'Bienvenido \n {self.usuario}')  # Etiqueta bienvenida / Welcome label
        self.us.place(x=400,y=1)
        self.Mostrar()           # Crea tabla / Creates table
        self.mostrarTabla()      # Rellena tabla / Fills table
        self.menus = tk.Menu(self.dos)      # Crea menú / Creates menu bar
        self.dos.config(menu=self.menus)    # Asigna menú / Assign menu bar
        self.archivos = tk.Menu(self.menus,tearoff=0)  # Submenú Archivo / File submenu
        self.archivos.add_command(label='Agregar',command=self.Crearusuario)
        self.indexAgregar = self.archivos.index("end")
        self.archivos.add_command(label='Modificar',command=self.Modificarus)
        self.indexModificar = self.archivos.index("end")
        self.archivos.add_command(label='Eliminar',command=self.Eliminarusr)
        self.indexEliminar = self.archivos.index("end")
        self.archivos.add_command(label='Salir',command=self.salir)
        self.menus.add_cascade(label='Archivo',menu=self.archivos)  # Desactivación por defecto / Disabled by default
        self.archivos.entryconfig(self.indexAgregar,state='disable')
        self.archivos.entryconfig(self.indexEliminar,state='disable')
        self.archivos.entryconfig(self.indexModificar,state='disable')
        self.roles()     # Activa opciones según rol / Enables options depending on user role
    def roles(self):
        if self.usuario == 'admin':                   # Administrador / Administrator
            self.archivos.entryconfig(self.indexAgregar,state='normal')
            self.archivos.entryconfig(self.indexEliminar,state='normal')
            self.archivos.entryconfig(self.indexModificar,state='normal')
        elif self.usuario.lower() == 'supervisor':    # Supervisor / Supervisor
            self.archivos.entryconfig(self.indexAgregar,state='normal')
            self.archivos.entryconfig(self.indexEliminar,state='disable')
            self.archivos.entryconfig(self.indexModificar,state='disable')
        elif self.usuario.lower() == 'jefe de area':  # Jefe de área / Department boss
            self.archivos.entryconfig(self.indexAgregar,state='disable')
            self.archivos.entryconfig(self.indexEliminar,state='normal')
            self.archivos.entryconfig(self.indexModificar,state='disable')
    # ----------------------------------------------------
    def Crearusuario(self):
        if len(self.usu.get()) != 0 and len(self.pas.get()) != 0:
            con = sqlite3.connect("Usuarios.db")      # Conecta BD / Connects DB
            cursor = con.cursor()                     # Cursor / Cursor
            cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)", (self.usu.get(), self.pas.get()))
            con.commit()
            con.close()
            self.Actualizartabla()                    # Actualiza tabla / Refresh table
            self.borrarcaja('Usuario agregado correctamente')  # Limpia y avisa / Clears & notifies
        else:
            messagebox.showerror('Error','Faltan Datos')  # Faltan datos / Missing data
    def Seleccionfila(self, event):
        try:
            index = self.tabla.selection()[0]        # Obtiene fila seleccionada / Gets selected row
        except:
            return
        valores = self.tabla.item(index,"values")    # Obtiene valores fila / Gets row values
        self.usu.delete(0,END)                       # Limpia entry usuario / Clears entry
        self.pas.delete(0,END)                       # Limpia entry password / Clears entry
        self.usu.insert(0,valores[1])                # Inserta usuario / Inserts username
        self.pas.insert(0,valores[2])                # Inserta password / Inserts password
    def Actualizartabla(self):
        for i in self.tabla.get_children():          # Elimina filas anteriores / Clears table
            self.tabla.delete(i)
        self.mostrarTabla()                          # Vuelve a cargar / Reload
    def Modificarus(self):
        try:
            index = self.tabla.selection()[0]        # Fila seleccionada / Selected row
        except:
            messagebox.showerror('Error','Elige un usuario')  # Error / Error
            return
        valores = self.tabla.item(index,"values")    # Obtiene valores / Gets values
        id = valores[0]                               # Toma ID / Gets ID
        if len(self.usu.get()) != 0 and len(self.pas.get()) != 0:
            u = self.usu.get()
            p = self.pas.get()
            con = sqlite3.connect("Usuarios.db")      # Conecta BD / Connects DB
            cursor = con.cursor()
            cursor.execute("UPDATE usuarios SET usuario=?, password=? WHERE id=?", (u, p, id))
            con.commit()
            con.close()
            self.Actualizartabla()
            self.borrarcaja('Usuario modificado correctamente')
        else:
            messagebox.showerror('Error','Faltan datos')
    def Eliminarusr(self):
        try:
            index = self.tabla.selection()[0]         # Fila seleccionada / Selected row
            valores = self.tabla.item(index,"values")
            id = int(valores[0])
            usuario = valores[1]
            if usuario == self.usuario:               # Evita auto-eliminarse / Prevent deleting yourself
                self.borrarcaja()
                messagebox.showerror('Error','No puedes eliminar tu propio usuario')
            else:
                con = sqlite3.connect("Usuarios.db")
                cursor = con.cursor()
                cursor.execute("DELETE FROM usuarios WHERE id=?", (id,))
                cursor.execute("UPDATE usuarios SET id = id - 1 WHERE id > ?", (id,))
                cursor.execute("DELETE FROM sqlite_sequence WHERE name='usuarios'")
                con.commit()
                con.close()
                self.Actualizartabla()
                self.borrarcaja('Usuario borrado correctamente')
        except:
            messagebox.showerror('Error','Elige un usuario')
    def salir(self):
        self.dos.destroy()            # Cierra ventana actual / Close window
        self.ven.destroy()            # Cierra ventana principal / Close main window
    def mostrarTabla(self):
        con = sqlite3.connect("Usuarios.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuarios")
        for i in cursor.fetchall():       # Agrega cada fila a tabla / Insert each row into table
            self.tabla.insert("",END,values=i)
        con.close()
    def Mostrar(self):
        columnas = ("ID","USUARIO","PASSWORD")        # Encabezados de tabla / Table columns
        self.tabla = ttk.Treeview(self.dos,columns=columnas,show='headings')
        self.tabla.place(x=10,y=100,width=350,height=190)
        for col in columnas:
            self.tabla.heading(col,text=col)          # Títulos / Headings
            self.tabla.column(col,anchor='center',width=30)
        scrolly = ttk.Scrollbar(self.dos,orient='vertical',command=self.tabla.yview)
        scrollx = ttk.Scrollbar(self.dos,orient='horizontal',command=self.tabla.xview)
        scrolly.place(x=360,y=90,height=200)
        scrollx.place(x=10,y=280,width=350)
        Label(self.dos,text='Escribe el usuario').place(x=10,y=10)
        self.usu = Entry(self.dos)
        self.usu.place(x=10,y=30)
        Label(self.dos,text='Escribe el password').place(x=150,y=10)
        self.pas = Entry(self.dos)
        self.pas.place(x=150,y=30)
        self.tabla.bind("<<TreeviewSelect>>",self.Seleccionfila)  # Evento de selección / Selection event
    def borrarcaja(self,mensaje=''):
        self.usu.delete(0,END)         # Limpia usuario / Clear username
        self.pas.delete(0,END)         # Limpia password / Clear password
        if mensaje:
            messagebox.showinfo('Listo',mensaje)   # Mensaje opcional / Optional popup
    def Regresar(self):
        self.dos.destroy()              # Cierra ventana / Close window
        self.ven.deiconify()            # Muestra ventana anterior / Show previous window
if __name__ == '__main__':
    crearBaseDatos()                    # Crea BD si no existe / Creates DB if not exists
    master = Tk()                       # Ventana TK principal / Main TK window
    app = Ventana(master)               # Crea objeto / Create app object
    app.Inicio()                        # Lanza interfaz / Launch interface
    master.mainloop()                   # Inicia loop / Start loop