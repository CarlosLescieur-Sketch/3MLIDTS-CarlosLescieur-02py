import tkinter as ttk

ventana = ttk.Tk()
ventana.title("Pratica 02 - PA")

lbName = ttk.Label(text="NOmbre: ")
lbName.place(x=50, y=70)

tbName = ttk.Entry()
tbName.place(x=110,y=70)

btnAcep = ttk.Button(ventana, text="Aceptar")
btnAcep.place(x=50,y=100)

btnCancel = ttk.Button(ventana, text="Cancelar")
btnCancel.place(x=110, y=100)

ventana.geometry("250x250")

ventana.mainloop()
