import os
import PySimpleGUI as sg

# Caminho para a pasta dos clientes
caminho_clientes = 'Tarefas Realizadas'

# Lista dos arquivos de clientes
arquivos_clientes = os.listdir(caminho_clientes)

# Lista com os nomes dos clientes (sem a extensão do arquivo)
clientes = [os.path.splitext(arquivo)[0] for arquivo in arquivos_clientes]

# Layout da janela
layout = [[sg.Text('Clientes que já realizaram tarefas', font=('Arial', 16))],
          [sg.Listbox(clientes, size=(30, len(clientes)), key='-CLIENTES-', font=('Arial', 14))],
          [sg.Button('Ver dados do cliente', font=('Arial', 14)),
           sg.Button('Pontos Obtidos', bind_return_key=True, font=('Arial', 14)),]]

# Criar a janela
janela = sg.Window('Tarefas Realizadas', layout, size=(405, 180))

while True:
    vezes1 = 0
    vezes2 = 0
    vezes3 = 0
    vezes4 = 0
    
    listacurtir = []
    listapostar = []
    listarepostar = []
    listacomentar = []
    curtir = 0
    Comentar = 0
    Repostar = 0
    Postar = 0
    conta = 0
    # Ler os eventos da janela
    evento, valores = janela.read()
    if evento == sg.WINDOW_CLOSED:
        # Fechar a janela
        break
    elif evento == 'Pontos Obtidos':
        # Obter o nome do cliente selecionado
        nome_cliente = valores['-CLIENTES-'][0]

        # Criar o caminho completo para o arquivo
        caminho_arquivo = os.path.join(caminho_clientes, f'{nome_cliente}.txt')

        # Ler as informações do arquivo
        with open(caminho_arquivo, 'r') as arquivo:
            linhas = arquivo.readlines()

        # Encontrar a linha que contém a pontuação total
        for linha in linhas:
            if 'Pontuação total' in linha:
                pontuacao_total = int(linha.split(':')[1].strip())
                conta+=pontuacao_total
        for linha in linhas:
            
            if 'Curtir' in linha:
                    vezes1 +=1
                    curtir = str(linha.split('-')[1].strip())
                    listacurtir.append(curtir)
        for linha in linhas:
            if 'Comentar' in linha:
                vezes2 +=1
                Comentar = str(linha.split('-')[1].strip())
                listacomentar.append(Comentar)
        for linha in linhas:
            if 'Repostar' in linha:
                vezes3 +=1
                Repostar = str(linha.split('-')[1].strip())
                listarepostar.append(Repostar)

        for linha in linhas:
            if 'Postar' in linha:
                vezes4 +=1
                Postar = str(linha.split('-')[1].strip())
                listapostar.append(Postar)

            
        sg.popup(f'O cliente "{nome_cliente}" tem {conta} pontos.\n\n{curtir} x {vezes1}\n\n{Comentar} x {vezes2}\n\n{Repostar} x {vezes3}\n\n{Postar} x {vezes4}', font=('Arial', 14))
    elif evento == 'Ver dados do cliente':
        # Obter o nome do cliente selecionado
        nome_cliente = valores['-CLIENTES-'][0]

        # Criar o caminho completo para o arquivo Excel
        caminho_arquivo = os.path.join('Clientes', f'{nome_cliente}.xlsx')

        # Ler as informações do arquivo Excel
        try:
            import pandas as pd
            dados = pd.read_excel(caminho_arquivo)
        except:
            sg.popup('Erro ao carregar o arquivo Excel')
            continue

        # Exibir as informações do cliente
        sg.popup(f'Nome: {dados["Nome"][0]}\nWhatsapp: {dados["Whatsapp"][0]}\nInstagram: {dados["Instagram"][0]}', font=('Arial', 14))

# Fechar a janela
janela.close()
