# EM CONSTRUÇÃO 🚧
"""
Entidade de NPC (Personagem Não Jogável). Representa comerciantes,
ferreiros e personagens de missão encontrados na masmorra.
"""


class NPC:
    """Personagem não jogável com diálogos e opções de interação."""

    def __init__(self, nome, tipo):
        # Nome do NPC exibido na tela
        self.nome = nome
        # Tipo de NPC: "comerciante", "ferreiro" ou "narrador"
        self.tipo = tipo
        # Lista de frases/diálogos disponíveis
        self.dialogos = []
        # Índice do diálogo sendo exibido no momento
        self.dialogo_atual = 0
        # Posição no mapa (coluna, linha em tiles)
        self.posicao = (0, 0)

    def interagir(self, jogador):
        # TODO: iniciar sequência de diálogo ou abrir loja, conforme o tipo
        pass

    def proximo_dialogo(self):
        # TODO: avançar para a próxima fala e encerrar ao chegar ao fim
        pass
