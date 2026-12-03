import tkinter as tk
from tkinter import ttk, messagebox


class VentanaLogin:
    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.raiz.title("Sistema de Login")
        self.raiz.geometry("350x200")
        self.raiz.resizable(False, False)

        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        marco = ttk.Frame(self.raiz, padding=20)
        marco.pack(expand=True, fill="both")

        lbl_titulo = ttk.Label(
            marco,
            text="INICIO DE SESIÓN",
            font=("Arial", 12, "bold")
        )
        lbl_titulo.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        lbl_correo = ttk.Label(marco, text="Correo Electrónico:")
        lbl_correo.grid(row=1, column=0, sticky="w", pady=5)

        self.txt_correo = ttk.Entry(marco, textvariable=self.var_correo, width=25)
        self.txt_correo.grid(row=1, column=1, pady=5, padx=(10, 0))

        lbl_contra = ttk.Label(marco, text="Contraseña:")
        lbl_contra.grid(row=2, column=0, sticky="w", pady=5)

        self.txt_contra = ttk.Entry(
            marco,
            textvariable=self.var_contra,
            show="*",
            width=25
        )
        self.txt_contra.grid(row=2, column=1, pady=5, padx=(10, 0))

        btn_ingresar = ttk.Button(
            marco,
            text="Ingresar",
            command=self.intentar_ingreso
        )
        btn_ingresar.grid(row=3, column=0, columnspan=2, pady=(15, 0))

    def intentar_ingreso(self) -> None:
        correo = self.var_correo.get().strip()
        contrasenia = self.var_contra.get().strip()

        if not correo or not contrasenia:
            messagebox.showwarning("Campos vacíos", "Por favor ingresa correo y contraseña.")
            return

        messagebox.showinfo("Datos capturados", f"Acceso registrado para:\n{correo}")


if __name__ == "__main__":
    raiz = tk.Tk()
    app = VentanaLogin(raiz)
    raiz.mainloop()