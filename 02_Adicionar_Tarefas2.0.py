import os
import openpyxl
import PySimpleGUI as sg
from datetime import datetime


agora = datetime.now()
# Caminho para a pasta dos clientes
caminho_clientes = 'Clientes'

# Lista dos arquivos de clientes
arquivos_clientes = os.listdir(caminho_clientes)

# Lista com os nomes dos clientes (sem a extensão do arquivo)
clientes = [os.path.splitext(arquivo)[0] for arquivo in arquivos_clientes]

# Dicionário com as tarefas e suas pontuações
tarefas = {'Curtir': 3, 'Comentar': 7, 'Repostar': 15, 'Postar': 30}

# Layout da janela
sg.theme('Dark')  # Define o tema da janela
layout = [[sg.Text('Selecione um cliente', font=('Helvetica', 16, 'bold'))],
          [sg.Listbox(clientes, size=(30, len(clientes)), key='-CLIENTES-', font=('Helvetica', 14))],
          [sg.Text('Tarefas realizadas', font=('Helvetica', 16, 'bold'))],
          [sg.Checkbox(tarefa, key=tarefa, font=('Helvetica', 14)) for tarefa in tarefas.keys()],
          [sg.Text('Multiplicador', font=('Helvetica', 16, 'bold')), sg.InputText(size=(3,1), key='-MULTIPLICADOR-', font=('Helvetica', 14)),sg.Text('x', font=('Helvetica', 16, 'bold'))],

          [sg.Text('Observações', font=('Helvetica', 16, 'bold'))],
          [sg.Multiline(size=(35, 5), key='-OBSERVACOES-', font=('Helvetica', 14))],
          [sg.Button('Salvar', bind_return_key=True, font=('Helvetica', 14)), sg.Button('Cancelar', font=('Helvetica', 14))]]

# Criar a janela
janela = sg.Window('Atrelar tarefas aos clientes', layout)

while True:
    # Ler os eventos da janela
    evento, valores = janela.read()
    if evento == sg.WINDOW_CLOSED or evento == 'Cancelar':
        # Fechar a janela
        break
    elif evento == 'Salvar':
        # Obter o nome do cliente selecionado
        multiplicador = valores['-MULTIPLICADOR-']

        nome_cliente = valores['-CLIENTES-'][0]

        # Obter as tarefas realizadas
        tarefas_realizadas = [tarefa for tarefa in tarefas.keys() if valores[tarefa]]

        # Obter a pontuação total das tarefas realizadas
        pontuacao_total = sum([tarefas[tarefa] for tarefa in tarefas_realizadas]) * int(multiplicador)


        # Criar o nome do arquivo de texto com as informações do cliente
        nome_arquivo = f'Tarefas Realizadas\\{nome_cliente}.txt'

        # Criar o caminho completo para o arquivo
        caminho_arquivo = os.path.join(nome_arquivo)

        # Salvar as informações no arquivo
        # Salvar as informações no arquivo
        with open(caminho_arquivo, 'a') as arquivo:
            arquivo.write('-'*len(nome_cliente))
            arquivo.write(f'\nNome: {nome_cliente}')
            arquivo.write(f'\nData da tarefa: {agora}\n')
            arquivo.write('\nTarefas realizadas:\n')

            for tarefa in tarefas_realizadas:
                arquivo.write(f'- {tarefa} ({tarefas[tarefa]} pontos)\n')
            arquivo.write(f'\nMultiplicador: {int(multiplicador)}x\n')
            arquivo.write(f'\nObservações: {valores["-OBSERVACOES-"]}\n')
            arquivo.write(f'\nPontuação total: {pontuacao_total}\n')
            arquivo.write('-'*len(nome_cliente))

        # Mostrar mensagem de conclusão
        sg.popup('Dados salvos com sucesso!', font=('Helvetica', 14))

        # Redefinir as seleções de tarefas realizadas na janela
        for tarefa in tarefas.keys():
            janela[tarefa].update(False)
