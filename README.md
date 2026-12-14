# Análise de partidas de futebol

Projeto em Python para buscar e explorar eventos de partidas de futebol
disponibilizados nos dados abertos da StatsBomb. Nesta etapa, o código permite
carregar os eventos de uma partida e conferir um resumo básico no terminal.

## Requisitos

- Python 3.9 ou superior
- Acesso à internet para consultar os dados da StatsBomb

## Configuração

No PowerShell, na pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Executar

Para consultar a partida de exemplo (Argentina x França, final da Copa do
Mundo de 2022):

```powershell
python -m scripts.check_match
```

Para consultar outra partida disponível nos dados abertos da StatsBomb, passe
o ID como argumento:

```powershell
python -m scripts.check_match 3869685
```

O script exibe os times encontrados, a quantidade de eventos e uma amostra dos
primeiros dez eventos. A consulta depende de acesso à internet. Credenciais não
são necessárias para os dados abertos; a biblioteca pode exibir um aviso de
ausência de credenciais, sem impedir essa consulta.

## Estrutura atual

```text
app/
  data.py                 Busca e organiza os dados da partida
scripts/
  check_match.py          Verificação rápida pelo terminal
docs/
  ARCHITECTURE.md         Arquitetura e fluxo atuais
requirements.txt          Dependências de execução
requirements-dev.txt      Dependências de desenvolvimento
```

O carregamento dos eventos está em `app/data.py`. As consultas recentes ficam
em cache durante a execução para evitar chamadas repetidas à fonte de dados.