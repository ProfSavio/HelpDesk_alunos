# HelpDesk — TechSolutions

## Apresentação

O HelpDesk é um sistema web interno da empresa fictícia TechSolutions. Ele permite registrar solicitações de suporte técnico e acompanhar o andamento dos chamados realizados pelos funcionários.

O sistema foi desenvolvido como aplicação de referência para a disciplina **Testes de Sistemas**, do curso Técnico em Informática para Internet.

## Objetivo do sistema

Centralizar o registro e o acompanhamento de problemas relacionados aos recursos de tecnologia da informação da empresa.

## Tecnologias utilizadas

- Python 3.10 ou superior
- Flask
- HTML
- CSS
- Jinja2 (integrado ao Flask)
- Armazenamento temporário em memória

## Estrutura de diretórios

```text
HelpDesk/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── models/
│   ├── __init__.py
│   └── ticket.py
├── services/
│   ├── __init__.py
│   └── ticket_service.py
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── ticket_form.html
    └── ticket_detail.html
```

## Requisitos para execução

- Python 3.10 ou superior instalado.
- Terminal PowerShell no Windows ou terminal equivalente no Linux/macOS.
- Navegador web atualizado.

## Instalação no Windows (PowerShell)

Abra o PowerShell na pasta em que deseja armazenar o projeto.

```powershell
# Criar a pasta do projeto e acessá-la
mkdir HelpDesk
cd HelpDesk

# Criar o ambiente virtual
python -m venv venv

# Ativar o ambiente virtual
.\venv\Scripts\Activate.ps1

# Instalar as dependências
pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação do ambiente virtual, execute o comando abaixo na sessão atual e tente ativar novamente:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

> Se você recebeu a pasta completa do projeto, não é necessário criar novamente os arquivos. Abra o terminal dentro da pasta `HelpDesk` e comece pela criação/ativação do ambiente virtual.

## Instalação no Linux/macOS

```bash
# Acessar a pasta do projeto
cd HelpDesk

# Criar o ambiente virtual
python3 -m venv venv

# Ativar o ambiente virtual
source venv/bin/activate

# Instalar as dependências
pip install -r requirements.txt
```

## Inicialização

Com o ambiente virtual ativado e o terminal aberto na pasta principal do projeto:

```bash
python app.py
```

A aplicação será disponibilizada no endereço:

**http://127.0.0.1:5000**

Para utilizar outra porta no Windows PowerShell:

```powershell
$env:HELPDESK_PORT="5001"
python app.py
```

No Linux/macOS:

```bash
HELPDESK_PORT=5001 python app.py
```

A aplicação utilizará a porta 5001 nesse exemplo.

## Encerramento

Para interromper o servidor, pressione `Ctrl + C` no terminal em que a aplicação está sendo executada.

Para desativar o ambiente virtual:

```bash
deactivate
```

## Funcionalidades disponíveis

1. **Cadastrar chamado:** registrar uma nova solicitação de suporte.
2. **Consultar chamados:** visualizar os chamados cadastrados.
3. **Visualizar detalhes:** consultar todas as informações de um chamado específico.
4. **Filtrar por situação:** exibir chamados abertos, em atendimento ou resolvidos.
5. **Alterar situação:** atualizar o andamento de um chamado.
6. **Editar chamado:** modificar título, descrição, e-mail e prioridade.
7. **Excluir chamado:** remover um registro do sistema.
8. **Indicadores:** visualizar a quantidade de chamados por situação.

## Campos dos chamados

| Campo | Descrição |
|---|---|
| ID | Identificador único do chamado. |
| Título | Resumo do problema ou solicitação. |
| Descrição | Detalhamento do problema relatado. |
| E-mail | Endereço de e-mail do solicitante. |
| Prioridade | Classificação baixa, normal ou alta. |
| Situação | Estado atual: aberto, em atendimento ou resolvido. |

## Perfis de utilização

O sistema disponibiliza três perfis simulados:

- **Solicitante:** funcionário que registra e acompanha solicitações.
- **Atendente:** profissional responsável pelo atendimento dos chamados.
- **Administrador:** perfil com atribuições administrativas.

O seletor **Perfil em uso**, disponível na interface, permite alternar entre os perfis para fins de utilização do sistema. Essa identificação é simulada e não representa um mecanismo real de autenticação.

## Regras de negócio

O sistema deve respeitar as seguintes regras:

1. Todo chamado deve possuir título, descrição e e-mail válido.
2. Título e descrição não podem conter apenas espaços em branco.
3. A prioridade deve aceitar exclusivamente os valores `baixa`, `normal` ou `alta`.
4. Quando nenhuma prioridade for informada, deve ser utilizado o valor `normal`.
5. Todo novo chamado deve iniciar com a situação `aberto`.
6. Somente usuários com perfil `atendente` ou `administrador` podem alterar a situação de um chamado.
7. Um chamado não pode passar diretamente de `aberto` para `resolvido`; deve passar primeiro por `em atendimento`.

## Dados de demonstração

Ao iniciar, o sistema carrega chamados fictícios com diferentes solicitantes, prioridades e situações. Os dados são armazenados em memória e voltam ao estado inicial quando a aplicação é reiniciada.

## Observações

Esta versão possui finalidade didática. Não utiliza banco de dados e não implementa autenticação real de usuários. Não deve ser utilizada como sistema de produção.
