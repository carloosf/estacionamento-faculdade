import math


class Automovel:

    def __init__(self, placa, descricao, cor):
        self._placa = placa
        self._descricao = descricao
        self._cor = cor

    @property
    def placa(self):
        return self._placa

    @property
    def descricao(self):
        return self._descricao

    @property
    def cor(self):
        return self._cor

    @property
    def categoria(self):
        raise NotImplementedError

    def _fator(self):
        return 1.0

    def calcular_taxa(self, horas):
        periodos = max(1, math.ceil(horas))
        total = (2.00 + periodos * 3.00) * self._fator()
        return round(total, 2)

    def __str__(self):
        return (
            f"[{self.categoria.upper()}] {self.placa} "
            f"- {self.descricao} ({self.cor})"
        )


class Sedan(Automovel):

    @property
    def categoria(self):
        return "sedan"

    def _fator(self):
        return 1.0


class Motocicleta(Automovel):

    @property
    def categoria(self):
        return "motocicleta"

    def _fator(self):
        return 0.5


class Picape(Automovel):

    @property
    def categoria(self):
        return "picape"

    def _fator(self):
        return 1.5


class Box:

    def __init__(self, codigo, numero, status=False):
        self._codigo = codigo
        self._numero = numero
        self._status = status

    @property
    def codigo(self):
        return self._codigo

    @property
    def numero(self):
        return self._numero

    @property
    def status(self):
        return self._status

    @property
    def livre(self):
        return not self._status

    def __str__(self):
        situacao = "OCUPADO" if self._status else "LIVRE"
        return f"Box {self._numero} - {situacao}"


class Registro:

    def __init__(self, codigo, automovel_id, box_id, entrada,
                 saida=None, total_pago=None):
        self._codigo = codigo
        self._automovel_id = automovel_id
        self._box_id = box_id
        self._entrada = entrada
        self._saida = saida
        self._total_pago = total_pago

    @property
    def codigo(self):
        return self._codigo

    @property
    def automovel_id(self):
        return self._automovel_id

    @property
    def box_id(self):
        return self._box_id

    @property
    def entrada(self):
        return self._entrada

    @property
    def saida(self):
        return self._saida

    @property
    def total_pago(self):
        return self._total_pago

    def __str__(self):
        s = self._saida if self._saida else "Estacionado"
        v = f"R$ {self._total_pago:.2f}" if self._total_pago else "-"
        return (
            f"Registro #{self._codigo} | Automovel {self._automovel_id} | "
            f"Box {self._box_id} | Entrada: {self._entrada} | "
            f"Saida: {s} | Valor: {v}"
        )
