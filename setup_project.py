"""
setup_project.py — Gerador interativo de arquivos para o Dungeon RPG.
Execute com: python setup_project.py
Requer apenas Python padrao (os, pathlib, sys).
"""
import os
import sys
from pathlib import Path

# ═══ CORES ANSI PARA TERMINAL ═══
VERDE   = "\033[92m"
AMARELO = "\033[93m"
AZUL    = "\033[94m"
CIANO   = "\033[96m"
RESET   = "\033[0m"
NEGRITO = "\033[1m"

# Pasta raiz do projeto (mesma pasta deste script)
RAIZ = Path(__file__).parent


# ═══════════════════════════════════════════════════════
#  UTILITÁRIOS
# ═══════════════════════════════════════════════════════

def criar_arquivo(caminho: Path, conteudo: str) -> bool:
    """Cria um arquivo se nao existir. Retorna True se criado."""
    if caminho.exists():
        print(f"  {AMARELO}⚠ Ja existe (nao sobrescrito): {caminho}{RESET}")
        return False
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(conteudo, encoding="utf-8")
    print(f"  {VERDE}✓ Criado: {caminho}{RESET}")
    return True


def confirmar(mensagem: str) -> bool:
    """Pede confirmacao s/n ao usuario."""
    while True:
        resposta = input(f"\n{AZUL}{mensagem}? (s/n): {RESET}").strip().lower()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("  Digite s para sim ou n para nao.")


def cabecalho(titulo: str):
    print(f"\n{NEGRITO}{CIANO}{'─'*42}")
    print(f"  {titulo}")
    print(f"{'─'*42}{RESET}")


# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — BASE
# ═══════════════════════════════════════════════════════

_MAIN_PY = '''\
import pygame
from src.core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((20, 20, 35))   # fundo escuro da masmorra
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
'''

_SETTINGS_PY = '''\
# ═══ CONFIGURACOES GERAIS DO JOGO ═══
TITLE         = "Dungeon RPG"
SCREEN_WIDTH  = 800
SCREEN_HEIGHT = 600
FPS           = 60
TILE_SIZE     = 32  # tamanho de cada tile do mapa em pixels
SPRITE_SIZE   = 32  # tamanho dos sprites do jogador/inimigo em pixels

# Cores (R, G, B)
BLACK     = (0,   0,   0)
WHITE     = (255, 255, 255)
DARK_BG   = (20,  20,  35)
GOLD      = (212, 175, 55)
HP_GREEN  = (50,  180, 50)
MANA_BLUE = (50,  100, 200)
RED       = (200, 50,  50)

# Caminhos dos assets (relativos a raiz do projeto)
SPRITES_PATH     = "assets/images/sprites/"
BACKGROUNDS_PATH = "assets/images/backgrounds/"
TILESETS_PATH    = "assets/images/tilesets/"
ITEMS_PATH       = "assets/images/items/"
UI_PATH          = "assets/images/ui/"
FONTS_PATH       = "assets/fonts/"
'''

_GAME_PY = '''\
# EM CONSTRUCAO
"""
Classe principal do jogo. Gerencia o loop principal e as transicoes entre cenas.
"""
import pygame
from src.core.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE


class Game:
    """Controla o loop principal do jogo e o gerenciador de cenas."""

    def __init__(self):
        # Tela principal do pygame
        self.screen = None
        # Relogio para controlar o FPS
        self.clock = None
        # Estado de execucao do jogo
        self.running = False
        # Gerenciador de cenas ativo
        self.scene_manager = None

    def inicializar(self):
        # TODO: implementar configuracao inicial do pygame e da janela
        pass

    def executar(self):
        # TODO: implementar loop principal (eventos -> atualizar -> desenhar)
        pass

    def encerrar(self):
        # TODO: implementar limpeza de recursos e saida do pygame
        pass
'''

_SCENE_MANAGER_PY = '''\
# EM CONSTRUCAO
"""
Gerenciador de cenas. Controla qual cena esta ativa e as transicoes entre elas.
Usa uma pilha: a cena do topo e a que esta sendo executada.
"""


class SceneManager:
    """Empilha e desempilha cenas (menu, mapa, batalha, etc.)."""

    def __init__(self):
        # Pilha de cenas ativas (a ultima e a atual)
        self.pilha_cenas = []
        # Referencia a cena do topo da pilha
        self.cena_atual = None

    def empurrar_cena(self, cena):
        # TODO: pausar cena atual e empilhar a nova
        pass

    def trocar_cena(self, cena):
        # TODO: substituir a cena atual pela nova
        pass

    def voltar(self):
        # TODO: desempilhar cena atual e retomar a anterior
        pass
'''

_README = '''\
# Dungeon RPG

RPG 2D de masmorra desenvolvido em Python com **pygame-ce**, com sistema de
combate por turnos inspirado em jogos classicos como Pokemon.

## Sobre o Jogo

Explore masmorras perigosas, enfrente monstros em batalhas por turnos e
evolua seu personagem coletando equipamentos e experiencia. Escolha entre
tres classes: **Guerreiro**, **Mago** ou **Arqueiro**.

## Requisitos

- Python 3.10+
- pygame-ce >= 2.4.0

## Instalacao

```
pip install -r requirements.txt
```

## Como Jogar

```
python main.py
```

## Configurar o Projeto (gerar arquivos modulo a modulo)

```
python setup_project.py
```

## Tecnologias

- **Python** - linguagem principal
- **pygame-ce** - biblioteca de jogos 2D (fork da comunidade do pygame)

Consulte `ARQUITETURA.md` para detalhes completos sobre a arquitetura.
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — MÓDULO COMBATE
# ═══════════════════════════════════════════════════════

_COMBAT_SYSTEM_PY = '''\
# EM CONSTRUCAO
"""
Sistema de combate por turnos estilo Pokemon. Gerencia a ordem de acoes,
calculo de dano, efeitos de status e condicao de fim de batalha.
"""


class CombatSystem:
    """Controla toda a logica de batalha por turnos."""

    def __init__(self):
        # Participantes da batalha [jogador, inimigo]
        self.participantes = []
        # Indice do participante que deve agir neste turno
        self.turno_atual = 0
        # Historico de mensagens geradas durante o combate
        self.log_batalha = []
        # Flag que indica se a batalha chegou ao fim
        self.batalha_encerrada = False
        # Resultado: "vitoria", "derrota" ou "fuga"
        self.resultado = None

    def iniciar_batalha(self, jogador, inimigo):
        # TODO: registrar participantes e determinar quem age primeiro (velocidade)
        pass

    def calcular_dano(self, atacante, defensor, habilidade):
        # TODO: formula: dano = ataque - defesa + variacao aleatoria pequena
        pass

    def verificar_fim_batalha(self):
        # TODO: retornar True se jogador ou inimigo chegou a 0 HP
        pass
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — MÓDULO INVENTÁRIO
# ═══════════════════════════════════════════════════════

_INVENTORY_SYSTEM_PY = '''\
# EM CONSTRUCAO
"""
Sistema de inventario do jogador. Gerencia itens coletados,
slots de equipamento e uso de consumiveis como pocoes.
"""


class InventorySystem:
    """Controla o inventario: adicionar, remover, equipar e usar itens."""

    def __init__(self):
        # Lista de itens carregados no inventario
        self.itens = []
        # Slots de equipamento (arma, armadura, amuleto)
        self.equipamentos = {"arma": None, "armadura": None, "amuleto": None}
        # Capacidade maxima de itens no inventario
        self.capacidade_maxima = 20

    def adicionar_item(self, item):
        # TODO: verificar capacidade antes de adicionar; retornar False se cheio
        pass

    def remover_item(self, item):
        # TODO: remover item da lista e retornar True se encontrado
        pass

    def usar_item(self, item, alvo):
        # TODO: aplicar efeito do item no alvo (ex: pocao restaura HP)
        pass
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — MÓDULO CENAS
# ═══════════════════════════════════════════════════════

_MAIN_MENU_PY = '''\
# EM CONSTRUCAO
"""
Cena do menu principal. Exibe as opcoes de Novo Jogo, Continuar e Sair
com fundo animado e logo do jogo.
"""


class MainMenu:
    """Tela inicial do jogo com as opcoes principais."""

    def __init__(self):
        # Opcoes disponiveis no menu
        self.opcoes = ["Novo Jogo", "Continuar", "Sair"]
        # Indice da opcao atualmente destacada
        self.opcao_selecionada = 0
        # Contador para animacoes do fundo
        self.timer_animacao = 0

    def tratar_eventos(self, eventos):
        # TODO: navegar opcoes com setas e confirmar com Enter/Espaco
        pass

    def atualizar(self):
        # TODO: incrementar timer e atualizar animacoes do fundo
        pass

    def desenhar(self, tela):
        # TODO: desenhar logo, lista de opcoes com destaque e fundo animado
        pass
'''

_CHARACTER_CREATION_PY = '''\
# EM CONSTRUCAO
"""
Cena de criacao de personagem. Permite digitar o nome e escolher a classe
(Guerreiro, Mago ou Arqueiro) com previa de atributos em tempo real.
"""


class CharacterCreation:
    """Tela de criacao e customizacao do personagem do jogador."""

    def __init__(self):
        # Nome digitado pelo jogador
        self.nome_jogador = ""
        # Classe selecionada: "warrior", "mage" ou "archer"
        self.classe_selecionada = None
        # Lista de classes carregadas do classes.json
        self.classes_disponiveis = []
        # Indice de navegacao entre as classes
        self.indice_classe = 0

    def tratar_eventos(self, eventos):
        # TODO: digitar nome, navegar classes com setas e confirmar com Enter
        pass

    def confirmar_criacao(self):
        # TODO: validar nome nao vazio e classe selecionada; criar Player
        pass

    def desenhar(self, tela):
        # TODO: campo de nome, cards de classe e painel de atributos
        pass
'''

_DUNGEON_MAP_PY = '''\
# EM CONSTRUCAO
"""
Cena do mapa da masmorra. Exibe o mapa 2D com tiles, o jogador e NPCs.
Detecta colisoes com paredes e encontros aleatorios com inimigos.
"""


class DungeonMap:
    """Tela de exploracao do mapa da masmorra."""

    def __init__(self):
        # Grade de tiles do mapa (lista 2D de IDs de tile)
        self.mapa_tiles = []
        # Referencia ao jogador posicionado no mapa
        self.jogador = None
        # Lista de NPCs e pontos de interesse no mapa
        self.entidades = []
        # Deslocamento da camera para centralizar o jogador
        self.camera_offset = [0, 0]
        # Contador de passos para disparar encontros aleatorios
        self.passos = 0

    def carregar_mapa(self, arquivo):
        # TODO: ler arquivo de dados e popular self.mapa_tiles
        pass

    def verificar_encontro(self):
        # TODO: a cada N passos sortear inimigo e trocar para cena Battle
        pass

    def desenhar(self, tela):
        # TODO: renderizar tiles visiveis, entidades e HUD sobre o mapa
        pass
'''

_BATTLE_PY = '''\
# EM CONSTRUCAO
"""
Cena de batalha por turnos. Exibe o jogador e o inimigo com barras de HP/mana
e um menu de acoes: Atacar, Habilidade, Item e Fugir.
"""


class Battle:
    """Tela de combate por turnos estilo Pokemon."""

    def __init__(self):
        # Referencia ao sistema de combate que processa a logica
        self.combat_system = None
        # Referencia ao sistema de inventario para usar itens
        self.inventory_system = None
        # Jogador participante da batalha
        self.jogador = None
        # Inimigo encontrado nesta batalha
        self.inimigo = None
        # Opcao selecionada no menu principal de batalha
        self.acao_selecionada = 0
        # Submenu ativo: None, "habilidades" ou "itens"
        self.submenu_ativo = None

    def iniciar(self, jogador, inimigo):
        # TODO: inicializar CombatSystem com os participantes
        pass

    def tratar_eventos(self, eventos):
        # TODO: navegar menu de acoes e confirmar escolha
        pass

    def desenhar(self, tela):
        # TODO: sprites, barras de HP/mana, menu de acoes e log de batalha
        pass
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — MÓDULO ENTIDADES
# ═══════════════════════════════════════════════════════

_PLAYER_PY = '''\
# EM CONSTRUCAO
"""
Entidade do jogador. Contem atributos, inventario e habilidades
carregados a partir da classe escolhida na criacao de personagem.
"""


class Player:
    """Representa o heroi controlado pelo jogador."""

    def __init__(self, nome, classe):
        # Nome do personagem
        self.nome = nome
        # Classe escolhida (guerreiro, mago, arqueiro)
        self.classe = classe
        # Pontos de vida atual e maximo
        self.hp = 0
        self.hp_max = 0
        # Pontos de mana atual e maximo
        self.mana = 0
        self.mana_max = 0
        # Atributos de combate
        self.ataque = 0
        self.defesa = 0
        self.velocidade = 0
        # Progressao do personagem
        self.nivel = 1
        self.experiencia = 0
        # Habilidades disponiveis para uso em batalha
        self.habilidades = []
        # Lista de itens no inventario
        self.inventario = []

    def carregar_da_classe(self, dados_classe):
        # TODO: preencher atributos a partir do dicionario lido do classes.json
        pass

    def ganhar_experiencia(self, quantidade):
        # TODO: adicionar XP e chamar subir_nivel() se atingir o limite
        pass

    def subir_nivel(self):
        # TODO: incrementar nivel e aumentar atributos proporcionalmente
        pass
'''

_ENEMY_PY = '''\
# EM CONSTRUCAO
"""
Entidade de inimigo. Carregada a partir do enemies.json.
Contem IA simples para escolha de acoes em batalha.
"""


class Enemy:
    """Representa um inimigo encontrado na masmorra."""

    def __init__(self, id_inimigo):
        # Identificador unico do inimigo (ex: "goblin", "dragon")
        self.id = id_inimigo
        # Nome exibido na tela de batalha
        self.nome = ""
        # Pontos de vida atual e maximo
        self.hp = 0
        self.hp_max = 0
        # Atributos de combate
        self.ataque = 0
        self.defesa = 0
        self.velocidade = 0
        # Recompensas ao ser derrotado
        self.experiencia = 0
        self.ouro = 0
        # Flag indicando se e chefe de fase
        self.eh_boss = False
        # Habilidades que pode usar em batalha
        self.habilidades = []

    def carregar_dados(self, dados_json):
        # TODO: preencher atributos a partir do dicionario lido do enemies.json
        pass

    def escolher_acao(self):
        # TODO: IA simples — escolher ataque basico ou habilidade aleatoria
        pass
'''

_NPC_PY = '''\
# EM CONSTRUCAO
"""
Entidade de NPC (Personagem Nao Jogavel). Representa comerciantes,
ferreiros e personagens de missao encontrados na masmorra.
"""


class NPC:
    """Personagem nao jogavel com dialogos e opcoes de interacao."""

    def __init__(self, nome, tipo):
        # Nome do NPC exibido na tela
        self.nome = nome
        # Tipo de NPC: "comerciante", "ferreiro" ou "narrador"
        self.tipo = tipo
        # Lista de falas/dialogos disponiveis
        self.dialogos = []
        # Indice do dialogo sendo exibido no momento
        self.dialogo_atual = 0
        # Posicao no mapa (coluna, linha em tiles)
        self.posicao = (0, 0)

    def interagir(self, jogador):
        # TODO: iniciar sequencia de dialogo ou abrir loja, conforme o tipo
        pass

    def proximo_dialogo(self):
        # TODO: avancar para a proxima fala e encerrar ao chegar ao fim
        pass
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — MÓDULO UI
# ═══════════════════════════════════════════════════════

_HUD_PY = '''\
# EM CONSTRUCAO
"""
HUD (Heads-Up Display) do jogo. Exibe HP, mana, nivel e miniatura do inventario
enquanto o jogador explora o mapa da masmorra.
"""


class HUD:
    """Interface sobreposta ao mapa com informacoes em tempo real do jogador."""

    def __init__(self):
        # Referencia ao jogador para ler HP, mana e nivel
        self.jogador = None
        # Posicao da barra de HP na tela (x, y)
        self.pos_barra_hp = (10, 10)
        # Posicao da barra de mana na tela (x, y)
        self.pos_barra_mana = (10, 35)
        # Posicao do texto de nivel na tela (x, y)
        self.pos_nivel = (10, 60)

    def definir_jogador(self, jogador):
        # TODO: vincular referencia ao jogador para leitura de atributos
        pass

    def desenhar(self, tela):
        # TODO: renderizar barras de HP/mana preenchidas e texto com nivel
        pass
'''

_BATTLE_UI_PY = '''\
# EM CONSTRUCAO
"""
Interface da tela de batalha. Exibe nomes, barras de HP/mana de ambos os
combatentes, menu de acoes e caixa de texto com o log do combate.
"""


class BattleUI:
    """Componentes visuais exibidos durante o combate por turnos."""

    def __init__(self):
        # Referencias aos combatentes para exibir atributos
        self.jogador = None
        self.inimigo = None
        # Opcoes do menu principal de batalha
        self.opcoes_menu = ["Atacar", "Habilidade", "Item", "Fugir"]
        # Indice da opcao atualmente selecionada
        self.opcao_selecionada = 0
        # Fila de mensagens do log de batalha (maximo 3 visiveis)
        self.mensagens = []

    def adicionar_mensagem(self, texto):
        # TODO: inserir texto no log e remover mensagens antigas se ultrapassar 3
        pass

    def desenhar(self, tela):
        # TODO: barras de HP/mana, sprites, menu de acoes e caixa de log
        pass
'''

# ═══════════════════════════════════════════════════════
#  CONTEÚDO DOS ARQUIVOS — DADOS JSON
# ═══════════════════════════════════════════════════════

_CLASSES_JSON = '''\
{
  "classes": [
    {
      "id": "warrior", "nome": "Guerreiro",
      "hp": 120, "mana": 40, "ataque": 15, "defesa": 12, "velocidade": 8,
      "habilidades": ["Golpe Poderoso", "Defender"],
      "sprite_pasta": "assets/images/sprites/player/warrior/"
    },
    {
      "id": "mage", "nome": "Mago",
      "hp": 70, "mana": 120, "ataque": 18, "defesa": 6, "velocidade": 9,
      "habilidades": ["Bola de Fogo", "Escudo Arcano"],
      "sprite_pasta": "assets/images/sprites/player/mage/"
    },
    {
      "id": "archer", "nome": "Arqueiro",
      "hp": 90, "mana": 60, "ataque": 14, "defesa": 8, "velocidade": 14,
      "habilidades": ["Flecha Dupla", "Evasao"],
      "sprite_pasta": "assets/images/sprites/player/archer/"
    }
  ]
}
'''

_ENEMIES_JSON = '''\
{
  "inimigos": [
    {
      "id": "goblin", "nome": "Goblin",
      "hp": 30, "hp_max": 30, "ataque": 8, "defesa": 4, "velocidade": 12,
      "experiencia": 15, "ouro": 5,
      "habilidades": ["Mordida", "Fugir"],
      "eh_boss": false,
      "sprite_pasta": "assets/images/sprites/enemies/goblin/"
    },
    {
      "id": "skeleton", "nome": "Esqueleto",
      "hp": 45, "hp_max": 45, "ataque": 12, "defesa": 6, "velocidade": 8,
      "experiencia": 25, "ouro": 8,
      "habilidades": ["Golpe Osseo", "Lancar Osso"],
      "eh_boss": false,
      "sprite_pasta": "assets/images/sprites/enemies/skeleton/"
    },
    {
      "id": "golem", "nome": "Golem de Pedra",
      "hp": 80, "hp_max": 80, "ataque": 18, "defesa": 15, "velocidade": 4,
      "experiencia": 60, "ouro": 20,
      "habilidades": ["Soco de Pedra", "Defesa de Rocha"],
      "eh_boss": false,
      "sprite_pasta": "assets/images/sprites/enemies/golem/"
    },
    {
      "id": "dragon", "nome": "Dragao Anciao",
      "hp": 300, "hp_max": 300, "ataque": 35, "defesa": 25, "velocidade": 10,
      "experiencia": 500, "ouro": 200,
      "habilidades": ["Sopro de Fogo", "Garras Afiadas", "Rugido do Terror"],
      "eh_boss": true,
      "sprite_pasta": "assets/images/sprites/enemies/dragon/"
    }
  ]
}
'''

_ITEMS_JSON = '''\
{
  "itens": [
    {
      "id": "sword_rusty", "nome": "Espada Enferrujada", "tipo": "arma",
      "bonus_ataque": 5, "bonus_defesa": 0, "preco": 50,
      "descricao": "Uma espada velha com ferrugem, mas ainda funcional."
    },
    {
      "id": "bow_simple", "nome": "Arco Simples", "tipo": "arma",
      "bonus_ataque": 4, "bonus_defesa": 0, "preco": 45,
      "descricao": "Um arco de madeira basico para iniciantes."
    },
    {
      "id": "armor_leather", "nome": "Armadura de Couro", "tipo": "armadura",
      "bonus_ataque": 0, "bonus_defesa": 4, "preco": 60,
      "descricao": "Protecao leve feita de couro curtido."
    },
    {
      "id": "armor_chainmail", "nome": "Cota de Malha", "tipo": "armadura",
      "bonus_ataque": 0, "bonus_defesa": 8, "preco": 120,
      "descricao": "Armadura de aneis metalicos, equilibra protecao e mobilidade."
    },
    {
      "id": "amulet_stone", "nome": "Amuleto de Pedra", "tipo": "amuleto",
      "bonus_ataque": 2, "bonus_defesa": 2, "preco": 80,
      "descricao": "Um amuleto entalhado em pedra antiga que emana poder."
    },
    {
      "id": "potion_hp", "nome": "Pocao de Vida", "tipo": "consumivel",
      "efeito": "curar_hp", "valor": 30, "preco": 25,
      "descricao": "Restaura 30 pontos de vida ao ser consumida."
    },
    {
      "id": "potion_mana", "nome": "Pocao de Mana", "tipo": "consumivel",
      "efeito": "curar_mana", "valor": 30, "preco": 25,
      "descricao": "Restaura 30 pontos de mana ao ser consumida."
    }
  ]
}
'''

_NPCS_JSON = '''\
{
  "_comentario": "Em construcao",
  "npcs": []
}
'''

_PLACEHOLDER = "Coloque os arquivos PNG aqui (32x32 pixels por sprite)."


# ═══════════════════════════════════════════════════════
#  FUNÇÕES DE CRIAÇÃO POR MÓDULO
# ═══════════════════════════════════════════════════════

def _criar_inits():
    """Cria os __init__.py vazios de todos os pacotes src."""
    for pasta in ["src", "src/core", "src/scenes", "src/entities", "src/systems", "src/ui"]:
        criar_arquivo(RAIZ / pasta / "__init__.py", "")


def _criar_placeholders():
    """Cria arquivos placeholder nas pastas de assets."""
    pastas_assets = [
        "assets/images/backgrounds",
        "assets/images/sprites/player",
        "assets/images/sprites/enemies",
        "assets/images/sprites/npcs",
        "assets/images/tilesets",
        "assets/images/items",
        "assets/images/ui",
        "assets/images/effects",
        "assets/sounds",
        "assets/fonts",
    ]
    for pasta in pastas_assets:
        criar_arquivo(RAIZ / pasta / "_placeholder.txt", _PLACEHOLDER)


def criar_base():
    """Opcao 1 — Estrutura BASE."""
    if not confirmar("Criar modulo BASE (obrigatorio)"):
        return
    cabecalho("Criando estrutura BASE...")
    _criar_placeholders()
    _criar_inits()
    criar_arquivo(RAIZ / "main.py", _MAIN_PY)
    criar_arquivo(RAIZ / "requirements.txt", "pygame-ce>=2.4.0\n")
    criar_arquivo(RAIZ / "README.md", _README)
    criar_arquivo(RAIZ / "src" / "core" / "settings.py", _SETTINGS_PY)
    criar_arquivo(RAIZ / "src" / "core" / "game.py", _GAME_PY)
    criar_arquivo(RAIZ / "src" / "core" / "scene_manager.py", _SCENE_MANAGER_PY)


def criar_combate():
    """Opcao 2 — Modulo Combate."""
    if not confirmar("Criar modulo Combate"):
        return
    cabecalho("Criando modulo Combate...")
    criar_arquivo(RAIZ / "src" / "systems" / "__init__.py", "")
    criar_arquivo(RAIZ / "src" / "systems" / "combat_system.py", _COMBAT_SYSTEM_PY)


def criar_inventario():
    """Opcao 3 — Modulo Inventario."""
    if not confirmar("Criar modulo Inventario"):
        return
    cabecalho("Criando modulo Inventario...")
    criar_arquivo(RAIZ / "src" / "systems" / "__init__.py", "")
    criar_arquivo(RAIZ / "src" / "systems" / "inventory_system.py", _INVENTORY_SYSTEM_PY)


def criar_telas():
    """Opcao 4 — Modulo Telas (Cenas)."""
    if not confirmar("Criar modulo Telas (Cenas)"):
        return
    cabecalho("Criando modulo Telas...")
    criar_arquivo(RAIZ / "src" / "scenes" / "__init__.py", "")
    criar_arquivo(RAIZ / "src" / "scenes" / "main_menu.py", _MAIN_MENU_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "character_creation.py", _CHARACTER_CREATION_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "dungeon_map.py", _DUNGEON_MAP_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "battle.py", _BATTLE_PY)


def criar_entidades():
    """Opcao 5 — Modulo Entidades."""
    if not confirmar("Criar modulo Entidades"):
        return
    cabecalho("Criando modulo Entidades...")
    criar_arquivo(RAIZ / "src" / "entities" / "__init__.py", "")
    criar_arquivo(RAIZ / "src" / "entities" / "player.py", _PLAYER_PY)
    criar_arquivo(RAIZ / "src" / "entities" / "enemy.py", _ENEMY_PY)
    criar_arquivo(RAIZ / "src" / "entities" / "npc.py", _NPC_PY)


def criar_interface():
    """Opcao 6 — Modulo Interface (HUD/UI)."""
    if not confirmar("Criar modulo Interface (HUD/UI)"):
        return
    cabecalho("Criando modulo Interface...")
    criar_arquivo(RAIZ / "src" / "ui" / "__init__.py", "")
    criar_arquivo(RAIZ / "src" / "ui" / "hud.py", _HUD_PY)
    criar_arquivo(RAIZ / "src" / "ui" / "battle_ui.py", _BATTLE_UI_PY)


def criar_dados_json():
    """Opcao 7 — Modulo Dados JSON."""
    if not confirmar("Criar modulo Dados JSON"):
        return
    cabecalho("Criando arquivos JSON...")
    criar_arquivo(RAIZ / "data" / "classes.json", _CLASSES_JSON)
    criar_arquivo(RAIZ / "data" / "enemies.json", _ENEMIES_JSON)
    criar_arquivo(RAIZ / "data" / "items.json", _ITEMS_JSON)
    criar_arquivo(RAIZ / "data" / "npcs.json", _NPCS_JSON)


def criar_tudo():
    """Opcao 8 — Cria todos os modulos de uma vez."""
    if not confirmar("Criar TODOS os modulos de uma vez"):
        return
    cabecalho("Criando TUDO...")
    _criar_placeholders()
    _criar_inits()
    criar_arquivo(RAIZ / "main.py", _MAIN_PY)
    criar_arquivo(RAIZ / "requirements.txt", "pygame-ce>=2.4.0\n")
    criar_arquivo(RAIZ / "README.md", _README)
    criar_arquivo(RAIZ / "src" / "core" / "settings.py", _SETTINGS_PY)
    criar_arquivo(RAIZ / "src" / "core" / "game.py", _GAME_PY)
    criar_arquivo(RAIZ / "src" / "core" / "scene_manager.py", _SCENE_MANAGER_PY)
    criar_arquivo(RAIZ / "src" / "systems" / "combat_system.py", _COMBAT_SYSTEM_PY)
    criar_arquivo(RAIZ / "src" / "systems" / "inventory_system.py", _INVENTORY_SYSTEM_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "main_menu.py", _MAIN_MENU_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "character_creation.py", _CHARACTER_CREATION_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "dungeon_map.py", _DUNGEON_MAP_PY)
    criar_arquivo(RAIZ / "src" / "scenes" / "battle.py", _BATTLE_PY)
    criar_arquivo(RAIZ / "src" / "entities" / "player.py", _PLAYER_PY)
    criar_arquivo(RAIZ / "src" / "entities" / "enemy.py", _ENEMY_PY)
    criar_arquivo(RAIZ / "src" / "entities" / "npc.py", _NPC_PY)
    criar_arquivo(RAIZ / "src" / "ui" / "hud.py", _HUD_PY)
    criar_arquivo(RAIZ / "src" / "ui" / "battle_ui.py", _BATTLE_UI_PY)
    criar_arquivo(RAIZ / "data" / "classes.json", _CLASSES_JSON)
    criar_arquivo(RAIZ / "data" / "enemies.json", _ENEMIES_JSON)
    criar_arquivo(RAIZ / "data" / "items.json", _ITEMS_JSON)
    criar_arquivo(RAIZ / "data" / "npcs.json", _NPCS_JSON)


# ═══════════════════════════════════════════════════════
#  MENU PRINCIPAL
# ═══════════════════════════════════════════════════════

MENU = """
{negrito}╔══════════════════════════════════════╗
║    DUNGEON RPG - Configurar Projeto  ║
╠══════════════════════════════════════╣
║  [1] Estrutura BASE (obrigatorio)    ║
║  [2] Modulo: Combate                 ║
║  [3] Modulo: Inventario              ║
║  [4] Modulo: Telas (Cenas)           ║
║  [5] Modulo: Entidades               ║
║  [6] Modulo: Interface (HUD/UI)      ║
║  [7] Modulo: Dados JSON              ║
║  [8] CRIAR TUDO                      ║
║  [0] Sair                            ║
╚══════════════════════════════════════╝{reset}""".format(negrito=NEGRITO, reset=RESET)

ACOES = {
    "1": criar_base,
    "2": criar_combate,
    "3": criar_inventario,
    "4": criar_telas,
    "5": criar_entidades,
    "6": criar_interface,
    "7": criar_dados_json,
    "8": criar_tudo,
}


def main():
    print(f"\n{NEGRITO}{CIANO}Dungeon RPG — Gerador de Estrutura de Projeto{RESET}")
    print(f"Pasta destino: {RAIZ}\n")
    while True:
        print(MENU)
        escolha = input(f"{AZUL}Escolha uma opcao: {RESET}").strip()
        if escolha == "0":
            print(f"\n{VERDE}Ate logo!{RESET}\n")
            sys.exit(0)
        if escolha in ACOES:
            ACOES[escolha]()
        else:
            print(f"  {AMARELO}Opcao invalida. Escolha um numero de 0 a 8.{RESET}")


if __name__ == "__main__":
    main()
