import os
import PySimpleGUI as sg

# Criando a pasta "Tarefas Realizadas" caso não exista
if not os.path.exists("Tarefas Realizadas"):
    os.makedirs("Tarefas Realizadas")

# Função para carregar as tarefas de um cliente
def load_tasks(client):
    tasks = []
    file_name = f"Tarefas Realizadas/{client}.txt"
    with open(file_name, "r") as f:
        lines = f.readlines()
        for line in lines:
            if "Curtir" in line or "Comentar" in line or "Repostar" in line or "Postar" in line:
                tasks.append(line.strip())
    return tasks

# Função para criar a janela de ver as tarefas realizadas
def create_tasks_window(client):
    tasks = load_tasks(client)
    if not tasks:
        sg.popup(f"O cliente {client} ainda não tem tarefas registradas.", title="Tarefas Realizadas")
        return

    layout = [
        [sg.Text(f"Tarefas realizadas para o cliente {client}", font=("Arial", 14), justification="center")],
        [sg.Multiline("\n".join(tasks), size=(50, 10), font=("Arial", 12), disabled=True)],
        [sg.Button("Somar", font=("Arial", 12))],
        [sg.Button("Fechar", font=("Arial", 12))]
    ]

    window = sg.Window("Tarefas Realizadas", layout, finalize=True)

    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED or event == "Fechar":
            break

    window.close()

# Função para criar a janela principal
def create_main_window(clients):
    layout = [
        [sg.Listbox(clients, size=(30, 10), font=("Arial", 12), key="-CLIENTS-")],
        [sg.Button("Ver tarefas realizadas", font=("Arial", 12), key="-VIEW-")]
    ]

    window = sg.Window("Clientes", layout)

    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED:
            break
        elif event == "-VIEW-":
            selected_client = values["-CLIENTS-"]
            if selected_client:
                create_tasks_window(selected_client[0])

    window.close()

# Buscando todos os clientes salvos na pasta "Tarefas Realizadas"
clients = []
for file_name in os.listdir("Tarefas Realizadas"):
    client_name, extension = os.path.splitext(file_name)
    if extension == ".txt":
        clients.append(client_name)

# Criando a janela principal
create_main_window(clients)
