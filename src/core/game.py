# EM CONSTRUÇÃO 🚧
"""
Classe principal do jogo. Gerencia o loop principal e as transições entre cenas.
"""
import pygame
from src.core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE


class Game:
    """Controla o loop principal do jogo e o gerenciador de cenas."""

    def __init__(self):
        # Tela principal do pygame
        self.screen = None
        # Relógio para controlar o FPS
        self.clock = None
        # Estado de execução do jogo
        self.running = False
        # Gerenciador de cenas ativo
        self.scene_manager = None

    def inicializar(self):
        # TODO: implementar configuração inicial do pygame e da janela
        pass

    def executar(self):
        # TODO: implementar loop principal (eventos → atualizar → desenhar)
        pass

    def encerrar(self):
        # TODO: implementar limpeza de recursos e saída do pygame
        pass
