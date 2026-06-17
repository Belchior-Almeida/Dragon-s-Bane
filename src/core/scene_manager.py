# EM CONSTRUÇÃO 🚧
"""
Gerenciador de cenas. Controla qual cena está ativa e as transições entre elas.
Usa uma pilha: a cena do topo é a que está sendo executada.
"""


class SceneManager:
    """Empilha e desempilha cenas (menu, mapa, batalha, etc.)."""

    def __init__(self):
        # Pilha de cenas ativas (a última é a atual)
        self.pilha_cenas = []
        # Cena atual em execução (referência ao topo da pilha)
        self.cena_atual = None

    def empurrar_cena(self, cena):
        # TODO: pausar cena atual e empilhar a nova (ex: abrir inventário)
        pass

    def trocar_cena(self, cena):
        # TODO: substituir a cena atual pela nova (ex: menu → mapa)
        pass

    def voltar(self):
        # TODO: desempilhar cena atual e retomar a anterior
        pass
