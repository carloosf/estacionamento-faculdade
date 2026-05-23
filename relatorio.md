# Documentação Técnica — Controle de Estacionamento

## Resumo do Projeto

Aplicação de terminal criada em Python 3 com persistência em SQLite, atendendo aos requisitos da disciplina de Programação Orientada a Objetos. O sistema gerencia entrada, saída e tarifação de automóveis em um estacionamento de 20 boxes.

---

## 1. Execução

```bash
python main.py
```

O banco `dados_estacionamento.db` é criado automaticamente na primeira execução. Nenhuma biblioteca externa é necessária.

---

## 2. Estrutura de Arquivos

| Arquivo | Responsabilidade |
|---------|------------------|
| `main.py` | Interface de usuário via terminal (menu, entrada de dados, exibição) |
| `controle.py` | Classe `ControleEstacionamento` — regras de negócio e validações |
| `entidades.py` | Classes do domínio: automóveis, boxes, registros |
| `banco.py` | Módulo de banco de dados: conexão via context manager e inicialização do esquema |
| `schema.sql` | Script DDL com criação das tabelas e carga inicial das vagas |
| `relatorio.md` | Este documento |

---

## 3. Diagrama de Classes (POO)

### 3.1 Hierarquia de Automóveis

```
Automovel (classe base)
├── Sedan          → _fator() = 1.0 (tarifa normal)
├── Motocicleta    → _fator() = 0.5 (50% do valor)
└── Picape         → _fator() = 1.5 (150% do valor)
```

| Classe | Conceito POO aplicado |
|--------|-----------------------|
| `Automovel` | Classe base com atributos privados `_placa`, `_descricao`, `_cor` acessados exclusivamente via `@property` (**encapsulamento**). Possui o método `calcular_taxa(horas)` que aplica a regra de cobrança e chama `self._fator()` — sobrescrito por cada subclasse (**polimorfismo**). |
| `Sedan` | Herda de `Automovel` (**herança**), implementa `_fator()` retornando `1.0` |
| `Motocicleta` | Herda de `Automovel`, implementa `_fator()` retornando `0.5` |
| `Picape` | Herda de `Automovel`, implementa `_fator()` retornando `1.5` |

### 3.2 Outras Classes

| Classe | Descrição |
|--------|-----------|
| `Box` | Representa uma vaga do estacionamento. Atributos privados: `_codigo`, `_numero`, `_status` com acesso via `@property`. |
| `Registro` | Representa uma movimentação (entrada/saída). Atributos privados: `_codigo`, `_automovel_id`, `_box_id`, `_entrada`, `_saida`, `_total_pago` com acesso via `@property`. |
| `ControleEstacionamento` | Controlador principal (`controle.py`). Contém os métodos de cadastro, entrada, saída, listagem e histórico. Utiliza o banco de dados para persistir informações. |

---

## 4. Pilares da POO

### Encapsulamento
Todos os atributos das classes `Automovel`, `Box` e `Registro` são privados (prefixo `_`) e acessados exclusivamente via `@property`, garantindo que o estado interno não seja alterado diretamente de fora da classe.

### Herança
`Sedan`, `Motocicleta` e `Picape` são subclasses concretas de `Automovel`, herdando os atributos `_placa`, `_descricao`, `_cor` e os métodos `calcular_taxa()` e `__str__()`.

### Polimorfismo
O método `_fator()` é sobrescrito em cada subclasse (`Sedan`, `Motocicleta`, `Picape`) retornando um multiplicador diferente. O método `calcular_taxa()` da classe base invoca `self._fator()` sem saber qual subclasse está executando, alterando o valor final da tarifa conforme a categoria do automóvel.

---

## 5. Banco de Dados

### Tabela `automoveis`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `codigo` | INTEGER (PK) | Chave primária |
| `placa` | TEXT (UNIQUE) | Placa do automóvel (identificador único) |
| `descricao` | TEXT | Descrição / modelo |
| `cor` | TEXT | Cor |
| `categoria` | TEXT | Tipo: `sedan`, `motocicleta` ou `picape` |

### Tabela `boxes`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `codigo` | INTEGER (PK) | Chave primária |
| `numero` | INTEGER (UNIQUE) | Número identificador (1 a 20) |
| `status` | INTEGER | 0 = livre, 1 = ocupado |

### Tabela `registros`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `codigo` | INTEGER (PK) | Chave primária |
| `automovel_id` | INTEGER (FK) | Referência a `automoveis(codigo)` |
| `box_id` | INTEGER (FK) | Referência a `boxes(codigo)` |
| `entrada` | TEXT | Data/hora de entrada |
| `saida` | TEXT | Data/hora de saída (NULL = ainda estacionado) |
| `total_pago` | REAL | Valor calculado na saída (NULL = pendente) |

O estacionamento possui 20 boxes, numerados de 1 a 20, inseridos automaticamente na primeira execução via `banco.py`.

---

## 6. Regras de Tarifação

| Faixa | Valor |
|-------|-------|
| Até 1 hora (ou fração) | R$ 5,00 |
| Cada hora adicional | + R$ 3,00 |

Multiplicadores aplicados ao valor base:

| Categoria | Fator | Cálculo para 2 horas |
|-----------|-------|----------------------|
| Sedan | × 1.0 | R$ 5,00 + R$ 3,00 = R$ 8,00 |
| Motocicleta | × 0.5 | (R$ 5,00 + R$ 3,00) × 0,5 = R$ 4,00 |
| Picape | × 1.5 | (R$ 5,00 + R$ 3,00) × 1,5 = R$ 12,00 |

A fórmula implementada: `(2.00 + periodos * 3.00) * fator`, onde `periodos = max(1, ceil(horas))`. O arredondamento é feito para duas casas decimais com `round()`.

---

## 7. Validações

1. **Placa única**: não é permitido cadastrar duas vezes a mesma placa
2. **Entrada duplicada**: automóvel já estacionado não pode entrar novamente
3. **Box ocupado**: impede atribuir um box que já está em uso
4. **Saída sem entrada**: rejeita checkout de automóvel sem registro de entrada ativo
5. **Automóvel inexistente**: entrada e saída exigem cadastro prévio

---

## 8. Tecnologias

- **Linguagem**: Python 3 (type hints, `@property`, `pathlib`)
- **Persistência**: SQLite 3 (módulo nativo `sqlite3`, context manager `@contextmanager`)
- **Dependências**: nenhuma — apenas biblioteca padrão
