# EM CONSTRUÇÃO 🚧
"""
Sistema de inventário do jogador. Gerencia itens coletados,
slots de equipamento e uso de consumíveis como poções.
"""


class InventorySystem:
    """Controla o inventário: adicionar, remover, equipar e usar itens."""

    def __init__(self):
        # Lista de itens carregados no inventário
        self.itens = []
        # Slots de equipamento (arma, armadura, amuleto)
        self.equipamentos = {"arma": None, "armadura": None, "amuleto": None}
        # Capacidade máxima de itens no inventário
        self.capacidade_maxima = 20

    def adicionar_item(self, item):
        # TODO: verificar capacidade antes de adicionar; retornar False se cheio
        pass

    def remover_item(self, item):
        # TODO: remover item da lista e retornar True se encontrado
        pass

    def usar_item(self, item, alvo):
        # TODO: aplicar efeito do item no alvo (ex: poção restaura HP)
        pass
