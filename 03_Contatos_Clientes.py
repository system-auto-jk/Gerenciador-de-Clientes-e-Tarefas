import os
import PySimpleGUI as sg
import pandas as pd

# Caminho para a pasta dos clientes
caminho_clientes = 'Clientes'

# Layout da janela
layout = [[sg.Text('Selecione um cliente', font=('Arial', 16))],
          [sg.Listbox(os.listdir(caminho_clientes), size=(30, len(os.listdir(caminho_clientes))), key='-CLIENTES-', font=('Arial', 14))],
          [sg.Button('Ver dados do cliente', bind_return_key=True, font=('Arial', 14)), sg.Button('Cancelar', font=('Arial', 14))]]

# Criar a janela
janela = sg.Window('Visualizar dados do cliente', layout, size=(500, 300))

while True:
    # Ler os eventos da janela
    evento, valores = janela.read()
    if evento == sg.WINDOW_CLOSED or evento == 'Cancelar':
        # Fechar a janela
        break
    elif evento == 'Ver dados do cliente':
        # Obter o nome do cliente selecionado
        nome_cliente = valores['-CLIENTES-'][0]
        
        # Criar o caminho completo para o arquivo do cliente
        caminho_arquivo = os.path.join(caminho_clientes, nome_cliente)

        # Ler as informações do arquivo excel do cliente
        dados_cliente = pd.read_excel(caminho_arquivo)

        # Exibir as informações do cliente em uma janela separada
        layout_dados = [[sg.Text(f'Nome: {dados_cliente["Nome"][0]}', font=('Arial', 14))],
                        [sg.Text(f'WhatsApp: {dados_cliente["Whatsapp"][0]}', font=('Arial', 14))],
                        [sg.Text(f'Instagram: {dados_cliente["Instagram"][0]}', font=('Arial', 14))],
                        [sg.Button('Ok', font=('Arial', 14))]]

        janela_dados = sg.Window(f'Dados do cliente: {nome_cliente}', layout_dados, size=(500, 300))

        while True:
            evento_dados, valores_dados = janela_dados.read()
            if evento_dados == sg.WINDOW_CLOSED or evento_dados == 'Ok':
                # Fechar a janela
                break

        janela_dados.close()

janela.close()
