from tkinter import *
from tkinter import messagebox


def limpiar_entradas():
    """Borra el texto de las casillas después de operar"""
    entradaDivisas.delete(0, END)
    entradaDescripcion.delete(0, END)


def sum():
    try:
        monto=int(entradaDivisas.get())
        descripcion= entradaDescripcion.get()
        nuevo_total=total.get()+monto
        total.set(nuevo_total)
        entradaResultados.delete(0,END)
        entradaResultados.insert(0,f"Ingreso: {descripcion} (+{monto})")
        
        limpiar_entradas()
    except:
        messagebox.showerror("Eror", "Ingresó una cadena de texto en el campo de divisas")

        
def restar():
    try: 
        monto=int(entradaDivisas.get())
        descripcion= entradaDescripcion.get()
        nuevo_total=total.get()-monto
        total.set(nuevo_total)
        entradaResultados.delete(0,END)
        entradaResultados.insert(0,f"Ingreso: {descripcion} (-{monto})")
        
        limpiar_entradas()
    except:
        messagebox.showerror("Eror", "Ingresó una cadena de texto en el campo de divisas")


root=Tk()
root.geometry("750x450")

total=IntVar(value=0)



#Entrada

#etiqueta de monto total
Label(root, text="Total acumulado: ").grid(row=0, column=0, padx=5)
entradaTotal=Entry(root, font=("Courier", 15), text="Total acumulado")
entradaTotal.config(state="disabled", textvariable=total, justify="center")
entradaTotal.grid(row=0, column=1, columnspan=6, padx=5, pady=5)

#etiqueta de movimiento
Label(root, text="Último movimiento: ").grid(row=1, column=0, padx=5)
entradaResultados=Entry(root, font=("Courier", 15), justify="center", width=50)
entradaResultados.grid(row=1, column=1, columnspan=6, padx=5, pady=20)

#etiqueta de monto
Label(root, text="Monto:").grid(row=2, column=0)
entradaDivisas=Entry(root, font=("Courier", 15))
entradaDivisas.grid(row=2, column=1, columnspan=2, padx=5, pady=5)

#etiqueta de descripción
Label(root, text="Descripción:").grid(row=2, column=3) 
entradaDescripcion=Entry(root, font=("Courier", 15))
entradaDescripcion.grid(row=2, column=4, columnspan=3, padx=5, pady=5)


#botones de ingreso y egreso
botonIngreso= Button(root, text="Ingreso", bd=5, bg="#90EE90",command=sum)
botonIngreso.grid(row=3, column=1, columnspan=2, padx=5, pady=20,sticky="we")

botonEgreso= Button(root, text="Egreso", bd=5, bg="#FF7F7F",command=restar)
botonEgreso.grid(row=3, column=4, columnspan=2, padx=5, pady=20, sticky="we")



root.mainloop()