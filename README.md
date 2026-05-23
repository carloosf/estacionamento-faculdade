# Controle de Estacionamento

Sistema acadêmico — gerenciamento de automóveis em estacionamento via terminal.

## Pré-requisito

- Python 3.10 ou superior

## Uso

```bash
python main.py
```

O banco de dados é criado automaticamente (`dados_estacionamento.db`).

## Funcionalidades

- Cadastro de automóveis com placa, descrição/modelo, cor e categoria
- Entrada e saída com registro de data/hora
- Tarifação automática conforme a categoria do automóvel
- Visualização de boxes livres e ocupados
- Histórico completo de registros

## Conceitos de POO empregados

- **Encapsulamento** — atributos privados (`_placa`, `_descricao`, `_cor`) acessados por `@property`
- **Herança** — `Sedan`, `Motocicleta` e `Picape` derivam de `Automovel`
- **Polimorfismo** — método `_fator()` sobrescrito em cada subclasse para alterar o cálculo da tarifa

## Stack

Python 3 + SQLite (biblioteca padrão, zero dependências externas)
