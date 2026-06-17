# EM CONSTRUÇÃO 🚧
"""
Cena do mapa da masmorra. Exibe o mapa 2D com tiles, o jogador e NPCs.
Detecta colisões com paredes e encontros aleatórios com inimigos.
"""


class DungeonMap:
    """Tela de exploração do mapa da masmorra."""

    def __init__(self):
        # Grade de tiles do mapa (lista 2D de IDs de tile)
        self.mapa_tiles = []
        # Referência ao jogador posicionado no mapa
        self.jogador = None
        # Lista de NPCs e pontos de interesse no mapa
        self.entidades = []
        # Deslocamento da câmera para centralizar o jogador
        self.camera_offset = [0, 0]
        # Contador de passos para disparar encontros aleatórios
        self.passos = 0

    def carregar_mapa(self, arquivo):
        # TODO: ler arquivo de dados e popular self.mapa_tiles
        pass

    def verificar_encontro(self):
        # TODO: a cada N passos sortear inimigo e trocar para cena Battle
        pass

    def desenhar(self, tela):
        # TODO: renderizar tiles visíveis, entidades e HUD sobre o mapa
        pass
