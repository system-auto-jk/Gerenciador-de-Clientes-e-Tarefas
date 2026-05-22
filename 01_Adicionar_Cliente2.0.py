import os
import pandas as pd
from datetime import datetime
import PySimpleGUI as sg

# Criando a pasta "Clientes" para armazenar os arquivos
if not os.path.exists("Clientes"):
    os.makedirs("Clientes")

# Função para salvar o cliente
def save_client(values):
    name = values['-NAME-']
    whatsapp = values['-WHATSAPP-']
    instagram = values['-INSTAGRAM-']

    # Verificando se todos os campos foram preenchidos
    if name == "" or whatsapp == "":
        sg.popup_error("Por favor, preencha todos os campos.")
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
    sg.popup("Cliente salvo com sucesso!")

    # Limpando os campos
    window['-NAME-'].update('')
    window['-WHATSAPP-'].update('')
    window['-INSTAGRAM-'].update('')

# Definindo o layout da interface gráfica
layout = [
    [sg.Text("Bem-vindo ao sistema de cadastro de clientes!", font=('Arial', 18))],
    [sg.Text("Nome:      ", font=('Arial', 14)), sg.InputText(key='-NAME-', size=(30,1), font=('Arial', 14))],
    [sg.Text("Whatsapp:", font=('Arial', 14)), sg.InputText(key='-WHATSAPP-', size=(30,1), font=('Arial', 14))],
    [sg.Text("Instagram:", font=('Arial', 14)), sg.InputText(key='-INSTAGRAM-', size=(30,1), font=('Arial', 14))],
    [sg.Button("Salvar", key='-SAVE-', font=('Arial', 14)), sg.Button("Sair", key='-EXIT-', font=('Arial', 14))]
]

# Criando a janela
window = sg.Window("Adicionar Cliente", layout)

# Loop para eventos da interface gráfica
while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED or event == '-EXIT-':
        break
    elif event == '-SAVE-':
        save_client(values)

# Fechando a janela
window.close()
