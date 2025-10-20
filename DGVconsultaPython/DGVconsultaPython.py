import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = "root"
DATABASE = "formulario"

root = None
entryBusqueda = None
treeusuario = None

def conectar():
    return mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )

def getusuario():
    sql = """
        SELECT id, nombre AS nombre, apellidos, telefono, estatura, edad, genero
        FROM registro
        ORDER BY id DESC;
    """
    
    cnx = None
    cur = None
    resultados = []
    
    try:
        cnx = conectar()
        cur = cnx.cursor(dictionary=True)
        cur.execute(sql)
        
        for fila in cur:
            resultados.append(fila)
            
    finally:
        if cur:
            try: 
                cur.close()
            except Exception: 
                pass
        if cnx:
            try: 
                cnx.close()
            except Exception: 
                pass
            
    return resultados

def buscarUsuarios(filtro):
    sql = """
        SELECT id, nombre AS nombre, apellidos, telefono, estatura, edad, genero
        FROM registro
        WHERE nombre LIKE %s OR apellidos LIKE %s OR telefono LIKE %s
        ORDER BY id DESC;
    """
    
    cnx = None
    cur = None
    resultados = []
    
    try:
        cnx = conectar()
        cur = cnx.cursor(dictionary=True)
        parametro = f"%{filtro}%"
        cur.execute(sql, (parametro, parametro, parametro))
        
        for fila in cur:
            resultados.append(fila)
            
    finally:
        if cur:
            try: 
                cur.close()
            except Exception: 
                pass
        if cnx:
            try: 
                cnx.close()
            except Exception: 
                pass
            
    return resultados

def configurarTreeview(tree):
    # Configurar columnas del Treeview
    tree["columns"] = ("id", "nombre", "apellidos", "telefono", "estatura",  "edad", "genero")
    
    # Configurar encabezados
    tree.heading("#0", text="")
    tree.heading("id", text="id")
    tree.heading("nombre", text="nombre")
    tree.heading("apellidos", text="apellidos")
    tree.heading("telefono", text="telefono")
    tree.heading("estatura", text="estatura")
    tree.heading("edad", text="edad")
    tree.heading("genero", text="genero")
    
    # Configurar columnas
    tree.column("#0", width=0, stretch=tk.NO)
    tree.column("id", width=50, minwidth=50)
    tree.column("nombre", width=120, minwidth=100)
    tree.column("apellidos", width=120, minwidth=100)
    tree.column("telefono", width=100, minwidth=90)
    tree.column("estatura", width=80, minwidth=70)
    tree.column("edad", width=60, minwidth=50)
    tree.column("genero", width=80, minwidth=70)

def llenarTreeview(tree, datos):
    # Limpiar treeview
    for item in tree.get_children():
        tree.delete(item)
    
    # Llenar con nuevos datos
    for usuario in datos:
        tree.insert("", tk.END, values=(
            usuario["id"],
            usuario["nombre"],
            usuario["apellidos"],
            usuario["telefono"],
            usuario["estatura"],
            usuario["edad"],
            usuario["genero"]
        ))

def btnBuscarClick():
    filtro = entryBusqueda.get().strip()
    
    try:
        if not filtro:
            resultados = getusuario()
        else:
            resultados = buscarUsuarios(filtro)
            
        llenarTreeview(treeusuario, resultados)
        
        if len(resultados) == 0:
            messagebox.showinfo("Sin resultados", "No se encontraron registros con ese criterio.")
            
    except Exception as ex:
        messagebox.showerror("Error", f"Error en la busqueda: {ex}")

def cargarusuario():
    try:
        lista = getusuario()
        llenarTreeview(treeusuario, lista)
    except Exception as ex:
        messagebox.showerror("Error", f"Error al cargar registros: {ex}")

def main():
    global root, entryBusqueda, treeusuario
    
    root = tk.Tk()
    root.title("Actividad 10 DBD - DataGridView")
    root.geometry("900x520")
    root.resizable(True, True)
    
    # Top bar (búsqueda)
    frmTop = tk.Frame(root)
    frmTop.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
    
    tk.Label(frmTop, text="Busqueda (nombre, apellidos o telefono):").pack(side=tk.LEFT)
    entryBusqueda = tk.Entry(frmTop, width=40)
    entryBusqueda.pack(side=tk.LEFT, padx=8)
    
    btnBuscar = tk.Button(frmTop, text="Buscar", command=btnBuscarClick)
    btnBuscar.pack(side=tk.LEFT, padx=5)
    
    btnVerTodos = tk.Button(frmTop, text="Ver Todos", command=cargarusuario)
    btnVerTodos.pack(side=tk.LEFT)
    
    # Grid
    frmGrid = tk.Frame(root)
    frmGrid.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
    
    treeusuario = ttk.Treeview(frmGrid)
    treeusuario.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    vsb = ttk.Scrollbar(frmGrid, orient="vertical", command=treeusuario.yview)
    hsb = ttk.Scrollbar(frmGrid, orient="horizontal", command=treeusuario.xview)
    treeusuario.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    
    vsb.pack(side=tk.RIGHT, fill=tk.Y)
    hsb.pack(side=tk.BOTTOM, fill=tk.X)
    
    configurarTreeview(treeusuario)
    
    # Cargar registros al iniciar
    cargarusuario()
    
    root.mainloop()

# --- Main ---
if __name__ == "__main__":
    main()
