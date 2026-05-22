import tkinter as tk
import os
import pandas as pd
from datetime import datetime
from tkinter import messagebox
# Criando a pasta "Clientes" para armazenar os arquivos
if not os.path.exists("Clientes"):
    os.makedirs("Clientes")

# Função para salvar o cliente
def save_client():
    name = name_entry.get()
    whatsapp = whatsapp_entry.get()
    instagram = instagram_entry.get()

    # Verificando se todos os campos foram preenchidos
    if name == "" or whatsapp == "":
        tk.messagebox.showerror(title="Erro", message="Por favor, preencha todos os campos.")
        return

    # Salvando o cliente em um arquivo Excel
    date_now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_name = f"Clientes/{name} {whatsapp} {date_now}.xlsx"

    df = pd.DataFrame({
        "Nome": [name],
        "Whatsapp": [whatsapp],
        "Instagram": [instagram]
    })

    df.to_excel(file_name, index=False)

    # Exibindo mensagem de sucesso
    tk.messagebox.showinfo(title="Sucesso", message="Cliente salvo com sucesso!")

    # Limpando os campos
    name_entry.delete(0, tk.END)
    whatsapp_entry.delete(0, tk.END)
    instagram_entry.delete(0, tk.END)

# Função para criar os widgets
def create_widgets():
    global name_entry, whatsapp_entry, instagram_entry

    # Labels
    tk.Label(root, text="Nome:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5)
    tk.Label(root, text="Whatsapp:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5)
    tk.Label(root, text="Instagram:", font=("Arial", 12)).grid(row=2, column=0, padx=5, pady=5)

    # Entries
    name_entry = tk.Entry(root, font=("Arial", 12))
    name_entry.grid(row=0, column=1, padx=5, pady=5)
    whatsapp_entry = tk.Entry(root, font=("Arial", 12))
    whatsapp_entry.grid(row=1, column=1, padx=5, pady=5)
    instagram_entry = tk.Entry(root, font=("Arial", 12))
    instagram_entry.grid(row=2, column=1, padx=5, pady=5)

    # Button
    tk.Button(root, text="Salvar", command=save_client, font=("Arial", 12)).grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# Criando a janela principal
root = tk.Tk()
root.title("Adicionar Cliente")
root.geometry("250x180")
root.resizable(False, False)

# Criando os widgets
create_widgets()

# Iniciando o loop principal da janela
root.mainloop()
