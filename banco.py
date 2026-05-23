from pathlib import Path
import sqlite3
from contextlib import contextmanager

PASTA_RAIZ = Path(__file__).resolve().parent
CAMINHO_BD = PASTA_RAIZ / "dados_estacionamento.db"


@contextmanager
def obter_conexao():
    conexao = sqlite3.connect(str(CAMINHO_BD))
    conexao.execute("PRAGMA foreign_keys = ON")
    conexao.row_factory = sqlite3.Row
    try:
        yield conexao
    finally:
        conexao.close()


def inicializar_banco():
    with obter_conexao() as conexao:
        cursor = conexao.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS automoveis (
                codigo    INTEGER PRIMARY KEY AUTOINCREMENT,
                placa     TEXT    UNIQUE NOT NULL,
                descricao TEXT    NOT NULL,
                cor       TEXT    NOT NULL,
                categoria TEXT    NOT NULL CHECK(categoria IN ('sedan', 'motocicleta', 'picape'))
            );

            CREATE TABLE IF NOT EXISTS boxes (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                numero INTEGER UNIQUE NOT NULL,
                status INTEGER NOT NULL DEFAULT 0
            );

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
        """)

        cursor.execute("SELECT COUNT(*) FROM boxes")
        if cursor.fetchone()[0] == 0:
            for n in range(1, 21):
                cursor.execute(
                    "INSERT INTO boxes (numero, status) VALUES (?, 0)", (n,)
                )

        conexao.commit()
