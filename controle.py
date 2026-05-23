from datetime import datetime
from entidades import Sedan, Motocicleta, Picape
from banco import obter_conexao, inicializar_banco


MAPA_FABRICA = {
    "sedan": Sedan,
    "motocicleta": Motocicleta,
    "picape": Picape,
}


class ControleEstacionamento:

    def __init__(self):
        inicializar_banco()

    @staticmethod
    def _construir_automovel(placa, descricao, cor, categoria):
        classe = MAPA_FABRICA.get(categoria)
        if classe is None:
            raise ValueError(f"Categoria desconhecida: {categoria}")
        return classe(placa, descricao, cor)

    def cadastrar_automovel(self, placa, descricao, cor, categoria):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()

            cursor.execute(
                "SELECT codigo FROM automoveis WHERE placa = ?",
                (placa.upper(),)
            )
            if cursor.fetchone() is not None:
                raise ValueError("Placa ja cadastrada no sistema.")

            automovel = self._construir_automovel(
                placa.upper(), descricao, cor, categoria
            )

            cursor.execute(
                "INSERT INTO automoveis (placa, descricao, cor, categoria) "
                "VALUES (?, ?, ?, ?)",
                (automovel.placa, automovel.descricao,
                 automovel.cor, automovel.categoria)
            )
            conexao.commit()
            return automovel

    def registrar_entrada(self, placa, numero_box):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()

            cursor.execute(
                "SELECT codigo FROM automoveis WHERE placa = ?",
                (placa.upper(),)
            )
            linha = cursor.fetchone()
            if linha is None:
                raise ValueError("Automovel nao cadastrado. Cadastre primeiro.")

            automovel_id = linha["codigo"]

            cursor.execute(
                "SELECT codigo FROM registros "
                "WHERE automovel_id = ? AND saida IS NULL",
                (automovel_id,)
            )
            if cursor.fetchone() is not None:
                raise ValueError("Este automovel ja esta estacionado.")

            cursor.execute(
                "SELECT codigo, status FROM boxes WHERE numero = ?",
                (numero_box,)
            )
            linha = cursor.fetchone()
            if linha is None:
                raise ValueError(f"Box {numero_box} inexistente.")
            if linha["status"]:
                raise ValueError(f"Box {numero_box} ja esta ocupado.")

            box_id = linha["codigo"]
            momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                "INSERT INTO registros (automovel_id, box_id, entrada) "
                "VALUES (?, ?, ?)",
                (automovel_id, box_id, momento)
            )
            cursor.execute(
                "UPDATE boxes SET status = 1 WHERE codigo = ?", (box_id,)
            )

            conexao.commit()
            return momento

    def registrar_saida(self, placa):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()

            cursor.execute(
                "SELECT codigo, placa, descricao, cor, categoria "
                "FROM automoveis WHERE placa = ?",
                (placa.upper(),)
            )
            linha = cursor.fetchone()
            if linha is None:
                raise ValueError("Automovel nao cadastrado.")

            automovel_id = linha["codigo"]
            categoria = linha["categoria"]

            cursor.execute(
                "SELECT codigo, box_id, entrada FROM registros "
                "WHERE automovel_id = ? AND saida IS NULL",
                (automovel_id,)
            )
            reg = cursor.fetchone()
            if reg is None:
                raise ValueError("Este automovel nao esta no estacionamento.")

            reg_id = reg["codigo"]
            box_id = reg["box_id"]
            entrada_dt = datetime.strptime(reg["entrada"], "%Y-%m-%d %H:%M:%S")
            saida_dt = datetime.now()

            horas = (saida_dt - entrada_dt).total_seconds() / 3600.0

            automovel = self._construir_automovel(
                linha["placa"], linha["descricao"],
                linha["cor"], categoria
            )
            total = automovel.calcular_taxa(horas)

            saida_str = saida_dt.strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                "UPDATE registros SET saida = ?, total_pago = ? "
                "WHERE codigo = ?",
                (saida_str, total, reg_id)
            )
            cursor.execute(
                "UPDATE boxes SET status = 0 WHERE codigo = ?", (box_id,)
            )

            conexao.commit()
            return saida_str, total, categoria

    def listar_estacionados(self):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute("""
                SELECT a.placa, a.descricao, a.cor, a.categoria,
                       b.numero, r.entrada
                FROM registros r
                JOIN automoveis a ON r.automovel_id = a.codigo
                JOIN boxes      b ON r.box_id       = b.codigo
                WHERE r.saida IS NULL
                ORDER BY r.entrada
            """)
            return cursor.fetchall()

    def historico(self):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute("""
                SELECT a.placa, a.descricao, a.categoria, b.numero,
                       r.entrada, r.saida, r.total_pago
                FROM registros r
                JOIN automoveis a ON r.automovel_id = a.codigo
                JOIN boxes      b ON r.box_id       = b.codigo
                ORDER BY r.entrada DESC
            """)
            return cursor.fetchall()

    def consultar_boxes(self):
        with obter_conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT numero, status FROM boxes ORDER BY numero"
            )
            return cursor.fetchall()
