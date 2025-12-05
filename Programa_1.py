"""Estructuras no lineales/bases de datos"""
from tkinter import*                  # Importa todos los elementos de tkinter / Imports all tkinter elements
from tkinter import messagebox        # Importa messagebox para mostrar mensajes / Imports messagebox to display alerts
class Principal():                    # Define la clase Principal / Defines the Principal class
    def __init__(self,master):        # Constructor recibe la ventana principal / Constructor receives main window
        self.ven = master             # Guarda la ventana en una variable / Stores the window in a variable
        self.ven.title('Practica 1, parcial 3')       # Título de la ventana / Window title
        ancho = 250                   # Ancho de la ventana / Window width
        alto = 200                    # Alto de la ventana / Window height
        ventana_alto = self.ven.winfo_screenwidth()   # Obtiene ancho de pantalla / Gets screen width
        ventana_ancho = self.ven.winfo_screenheight() # Obtiene alto de pantalla / Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)         # Calcula posición X centrada / Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)         # Calcula posición Y centrada / Calculates centered Y position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Asigna tamaño y posición / Sets size and position
    def inicio(self):                 # Crea los elementos iniciales / Creates initial widgets
        Label(self.ven, text="Escribe un numero").place(x=50,y=20)  # Etiqueta / Label
        self.n1 = Entry(self.ven)     # Entrada 1 / Entry 1
        self.n1.place(x=10,y=50)      # Posición / Position
        Label(self.ven, text="Escribe un numero").place(x=50,y=75)  # Segunda etiqueta / Second label
        self.n2 = Entry(self.ven)     # Entrada 2 / Entry 2
        self.n2.place(x=10,y=100)     # Posición / Position
        Button(self.ven, text="Enviar",width=15, command=self.enviar).place(x=50,y=130)  
        # Botón enviar que llama a enviar() / Send button that calls enviar()
        Button(self.ven, text="Salir",width=15, command=self.salir).place(x=50,y=160)
        # Botón salir que cierra la ventana / Exit button that closes the window
    def enviar(self):                 # Función para enviar los datos / Function to send data
        try:                          # Intenta convertir los datos / Try converting data to int
            n1 = int(self.n1.get())   # Obtiene número 1 / Gets number 1
            n2 = int(self.n2.get())   # Obtiene número 2 / Gets number 2
            self.n1.delete(0,END)     # Limpia entrada 1 / Clears entry 1
            self.n2.delete(0,END)     # Limpia entrada 2 / Clears entry 2
            self.ven.withdraw()       # Oculta ventana principal / Hides main window
            otra = Toplevel(self.ven) # Crea nueva ventana / Creates a new window
            Ventanados(otra,self.ven,n1,n2)  # Abre ventana secundaria / Opens secondary window
        except ValueError:            # Si algún dato no es número / If any value is not a number
            messagebox.showerror("ERROR","Algun dato no es numero")  # Muestra error / Shows error message
            self.n1.delete(0,END)     # Limpia entrada 1 / Clears entry 1
            self.n2.delete(0,END)     # Limpia entrada 2 / Clears entry 2
    def salir(self):                  # Función para salir / Function to exit
        self.ven.destroy()            # Cierra la ventana / Closes the window
class Ventanados():                  # Clase para segunda ventana / Class for second window
    def __init__(self,master,ven,a,b): # Constructor recibe valores y ventana / Constructor receives values and windows
        self.dos = master             # Ventana secundaria / Secondary window
        self.dos.title('Practica 2')  # Título / Title
        ancho = 250                   # Ancho / Width
        alto = 200                    # Alto / Height
        ventana_alto = self.dos.winfo_screenwidth()   # Ancho de pantalla / Screen width
        ventana_ancho = self.dos.winfo_screenheight() # Alto de pantalla / Screen height
        x = (ventana_alto // 2) - (ancho // 2)         # Centrar X / Center X
        y = (ventana_ancho // 2) - (alto // 2)         # Centrar Y / Center Y
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Asigna tamaño y posición / Sets size and position
        Label(self.dos, text="Hola mundo").place(x=50,y=50) # Etiqueta de ejemplo / Example label
        Button(self.dos,text="Regresar",width=10,command=self.regresar).place(x=50,y=100)  # Botón regresar / Back button
        Button(self.dos,text="Sumar",width=10,command=self.sumar).place(x=50,y=50)  # Botón sumar / Sum button
        self.ven = ven               # Guarda ventana principal / Stores main window
        self.n1 = a                  # Guarda número 1 / Stores number 1
        self.n2 = b                  # Guarda número 2 / Stores number 2
    def regresar(self):              # Función para regresar / Function to return
        self.dos.destroy             # Destruye ventana secundaria (pero falta paréntesis) / Destroys second window (missing parentheses)
        self.ven.deiconify()         # Muestra ventana principal / Shows main window
    def sumar(self):                 # Función para sumar / Function to add
        messagebox.showinfo("La suma",f"La suma de {self.n1} mas {self.n2} es \n {self.n1+self.n2}") # Muestra resultado / Shows result
if __name__=="__main__":            # Punto de entrada / Entry point
    master = Tk()                    # Crea ventana principal / Creates main window
    app = Principal(master)          # Instancia la clase Principal / Instantiates Principal
    app.inicio()                     # Inicia interfaz / Starts interface
    master.mainloop()                # Ejecuta el loop de tkinter / Runs tkinter main loop