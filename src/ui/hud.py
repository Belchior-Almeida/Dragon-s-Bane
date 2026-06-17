# EM CONSTRUÇÃO 🚧
"""
HUD (Heads-Up Display) do jogo. Exibe HP, mana, nível e miniatura do inventário
enquanto o jogador explora o mapa da masmorra.
"""


class HUD:
    """Interface sobreposta ao mapa com informações em tempo real do jogador."""

    def __init__(self):
        # Referência ao jogador para ler HP, mana e nível
        self.jogador = None
        # Posição da barra de HP na tela (x, y)
        self.pos_barra_hp = (10, 10)
        # Posição da barra de mana na tela (x, y)
        self.pos_barra_mana = (10, 35)
        # Posição do texto de nível na tela (x, y)
        self.pos_nivel = (10, 60)

    def definir_jogador(self, jogador):
        # TODO: vincular referência ao jogador para leitura de atributos
        pass

    def desenhar(self, tela):
        # TODO: renderizar barras de HP/mana preenchidas e texto com nível
        pass
