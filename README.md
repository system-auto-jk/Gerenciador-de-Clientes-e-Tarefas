# Gerenciador de Clientes e Tarefas

Sistema desktop simples em Python para cadastrar clientes, registrar tarefas realizadas e consultar a pontuacao acumulada de cada cliente.

O projeto usa interfaces graficas com Tkinter e PySimpleGUI, salva os clientes em arquivos Excel (`.xlsx`) e grava o historico de tarefas em arquivos de texto (`.txt`).

## Funcionalidades

- Cadastro de clientes com nome, WhatsApp e Instagram.
- Armazenamento automatico dos clientes na pasta `Clientes`.
- Registro de tarefas realizadas por cliente.
- Pontuacao por tipo de tarefa:
  - Curtir: 3 pontos
  - Comentar: 7 pontos
  - Repostar: 15 pontos
  - Postar: 30 pontos
- Multiplicador de pontuacao na versao `2.0` do cadastro de tarefas.
- Campo de observacoes para tarefas registradas.
- Consulta dos dados cadastrais do cliente.
- Consulta das tarefas realizadas.
- Soma dos pontos acumulados por cliente.

## Estrutura do Projeto

```text
.
|-- 01_Adicionar Cliente.py
|-- 01_Adicionar_Cliente2.0.py
|-- 02_Adicionar_Tarefa.py
|-- 02_Adicionar_Tarefas2.0.py
|-- 03_Contatos_Clientes.py
|-- 04_Ver_Tarefas_Realizadas_01.py
|-- 04_Tarefas Realizadas2.0.py
|-- Somar_Pontos.py
|-- Clientes/
`-- Tarefas Realizadas/
```

## Scripts

### `01_Adicionar Cliente.py`

Versao com Tkinter para cadastrar clientes. Cria a pasta `Clientes` caso ela nao exista e salva cada cliente em um arquivo Excel.

### `01_Adicionar_Cliente2.0.py`

Versao com PySimpleGUI para cadastrar clientes. Tambem salva os dados em Excel dentro da pasta `Clientes`.

### `02_Adicionar_Tarefa.py`

Versao inicial para vincular tarefas a um cliente. Lista os clientes cadastrados, permite marcar tarefas realizadas e salva um historico em arquivo `.txt`.

### `02_Adicionar_Tarefas2.0.py`

Versao mais completa para registrar tarefas. Inclui multiplicador de pontos e campo de observacoes. Esta e a versao mais indicada para uso.

### `03_Contatos_Clientes.py`

Lista os arquivos da pasta `Clientes` e permite visualizar os dados salvos no Excel de cada cliente.

### `04_Ver_Tarefas_Realizadas_01.py`

Lista os clientes com tarefas registradas e exibe as tarefas encontradas no arquivo `.txt`.

### `04_Tarefas Realizadas2.0.py`

Lista clientes com tarefas realizadas, exibe dados do cliente e calcula a pontuacao total a partir das linhas `Pontuacao total` registradas no arquivo de tarefas.

### `Somar_Pontos.py`

Script dedicado a somar os pontos acumulados de um cliente com base no historico salvo em `Tarefas Realizadas`.

## Requisitos

- Python 3.x
- pandas
- openpyxl
- PySimpleGUI
- Tkinter

O Tkinter normalmente ja vem instalado com o Python em ambientes Windows. As demais dependencias podem ser instaladas com:

```bash
pip install pandas openpyxl PySimpleGUI
```

## Como Executar

Clone o repositorio ou baixe os arquivos do projeto. Depois, abra um terminal na pasta do projeto e execute o script desejado.

Exemplo para cadastrar cliente:

```bash
python "01_Adicionar_Cliente2.0.py"
```

Exemplo para adicionar tarefas:

```bash
python "02_Adicionar_Tarefas2.0.py"
```

Exemplo para somar pontos:

```bash
python "Somar_Pontos.py"
```

Como alguns nomes de arquivo possuem espacos, use aspas ao executar pelo terminal.

## Fluxo de Uso Recomendado

1. Execute `01_Adicionar_Cliente2.0.py` para cadastrar um cliente.
2. Execute `02_Adicionar_Tarefas2.0.py` para registrar tarefas realizadas por esse cliente.
3. Execute `04_Tarefas Realizadas2.0.py` ou `Somar_Pontos.py` para consultar a pontuacao.
4. Execute `03_Contatos_Clientes.py` para consultar os dados cadastrais.

## Armazenamento dos Dados

### Clientes

Os clientes sao salvos em arquivos Excel na pasta `Clientes`.

Formato do nome do arquivo:

```text
Nome WhatsApp AAAA-MM-DD_HH-MM-SS.xlsx
```

Colunas salvas:

- `Nome`
- `Whatsapp`
- `Instagram`

### Tarefas Realizadas

As tarefas sao salvas em arquivos de texto na pasta `Tarefas Realizadas`.

Cada registro pode conter:

- Nome do cliente
- Data da tarefa
- Tarefas realizadas
- Pontos por tarefa
- Multiplicador
- Observacoes
- Pontuacao total

## Observacoes Tecnicas

- O projeto nao usa banco de dados. Todos os dados ficam em arquivos locais.
- A pasta `Clientes` precisa existir para os scripts de consulta e tarefa funcionarem corretamente.
- A pasta `Tarefas Realizadas` precisa existir para os scripts de consulta de tarefas funcionarem corretamente.
- Alguns scripts antigos usam padroes diferentes de caminho e nome de arquivo. Para uso diario, prefira as versoes `2.0`.
- O script `02_Adicionar_Tarefa.py` possui um caminho absoluto antigo no codigo. A versao `02_Adicionar_Tarefas2.0.py` usa caminho relativo e tende a funcionar melhor em outros computadores.
- Os scripts de consulta podem falhar se nenhum cliente for selecionado antes de clicar nos botoes.
- O projeto foi desenvolvido para uso local em desktop, especialmente no Windows.

## Possiveis Melhorias Futuras

- Unificar os scripts em uma unica aplicacao.
- Criar um menu principal para acessar cadastro, tarefas e relatorios.
- Substituir arquivos `.txt` por banco de dados SQLite.
- Adicionar validacao para campos obrigatorios e multiplicador.
- Corrigir inconsistencias entre nomes de arquivos de clientes e tarefas.
- Criar um arquivo `requirements.txt`.
- Melhorar o tratamento de erros quando pastas ou arquivos nao existem.

## Licenca

Este projeto ainda nao possui uma licenca definida. Antes de publicar no GitHub, recomenda-se adicionar um arquivo `LICENSE`.
