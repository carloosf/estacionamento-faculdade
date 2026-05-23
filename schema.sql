-- =============================================================
-- DDL — Sistema de Controle de Estacionamento
-- Banco: SQLite 3 (zero configuração)
-- =============================================================

-- Cadastro dos automóveis que podem acessar o estacionamento
CREATE TABLE IF NOT EXISTS automoveis (
    codigo    INTEGER PRIMARY KEY AUTOINCREMENT,
    placa     TEXT    UNIQUE NOT NULL,
    descricao TEXT    NOT NULL,
    cor       TEXT    NOT NULL,
    categoria TEXT    NOT NULL CHECK(categoria IN ('sedan', 'motocicleta', 'picape'))
);

-- Boxes disponíveis (20 posições)
CREATE TABLE IF NOT EXISTS boxes (
    codigo INTEGER PRIMARY KEY AUTOINCREMENT,
    numero INTEGER UNIQUE NOT NULL,
    status INTEGER NOT NULL DEFAULT 0
);

-- Histórico de entradas e saídas
CREATE TABLE IF NOT EXISTS registros (
    codigo       INTEGER PRIMARY KEY AUTOINCREMENT,
    automovel_id INTEGER NOT NULL,
    box_id       INTEGER NOT NULL,
    entrada      TEXT    NOT NULL,
    saida        TEXT,
    total_pago   REAL,
    FOREIGN KEY (automovel_id) REFERENCES automoveis(codigo),
    FOREIGN KEY (box_id)       REFERENCES boxes(codigo)
);

-- Inicialização dos 20 boxes
INSERT INTO boxes (numero, status) VALUES (1, 0);
INSERT INTO boxes (numero, status) VALUES (2, 0);
INSERT INTO boxes (numero, status) VALUES (3, 0);
INSERT INTO boxes (numero, status) VALUES (4, 0);
INSERT INTO boxes (numero, status) VALUES (5, 0);
INSERT INTO boxes (numero, status) VALUES (6, 0);
INSERT INTO boxes (numero, status) VALUES (7, 0);
INSERT INTO boxes (numero, status) VALUES (8, 0);
INSERT INTO boxes (numero, status) VALUES (9, 0);
INSERT INTO boxes (numero, status) VALUES (10, 0);
INSERT INTO boxes (numero, status) VALUES (11, 0);
INSERT INTO boxes (numero, status) VALUES (12, 0);
INSERT INTO boxes (numero, status) VALUES (13, 0);
INSERT INTO boxes (numero, status) VALUES (14, 0);
INSERT INTO boxes (numero, status) VALUES (15, 0);
INSERT INTO boxes (numero, status) VALUES (16, 0);
INSERT INTO boxes (numero, status) VALUES (17, 0);
INSERT INTO boxes (numero, status) VALUES (18, 0);
INSERT INTO boxes (numero, status) VALUES (19, 0);
INSERT INTO boxes (numero, status) VALUES (20, 0);
