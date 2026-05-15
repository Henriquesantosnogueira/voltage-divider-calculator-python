import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        vin = float(entry_vin.get())
        r1 = float(entry_r1.get())
        r2 = float(entry_r2.get())

        vout = vin * (r2 / (r1 + r2))

        resultado.config(
            text=f"Output voltage: {vout:.2f} V"
        )

    except ValueError:
        messagebox.showerror("Error", "Enter valid values!")

# Janela principal
janela = tk.Tk()
janela.title("Voltage Divider Calculator")
janela.geometry("300x250")

# Campo tensão
tk.Label(janela, text="Enter circuit voltage (V):").pack()
entry_vin = tk.Entry(janela)
entry_vin.pack()

# Campo R1
tk.Label(janela, text="Enter resistor 1 value (Ω):").pack()
entry_r1 = tk.Entry(janela)
entry_r1.pack()

# Campo R2
tk.Label(janela, text="Enter resistor 2 value (Ω):").pack()
entry_r2 = tk.Entry(janela)
entry_r2.pack()

# Botão calcular
tk.Button(janela, text="Calculate", command=calcular).pack(pady=10)
tk.Button(janela, text="Quit", command=calcular).pack(pady=10)

# Resultado
resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()