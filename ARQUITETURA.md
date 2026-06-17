# Arquitetura do Dungeon RPG

## Visao Geral

O Dungeon RPG e um jogo 2D de exploracao de masmorras com combate por turnos,
desenvolvido em Python puro com pygame-ce. A arquitetura segue o padrao
**Scene Manager** (gerenciador de cenas), amplamente usado em jogos indie,
onde cada "tela" do jogo e uma cena autonoma que pode ser empilhada ou trocada.

```
main.py
  └── Game (loop principal)
        └── SceneManager (pilha de cenas)
              ├── MainMenu
              ├── CharacterCreation
              ├── DungeonMap ◄── HUD sobreposto
              └── Battle     ◄── BattleUI sobreposto
```

---

## Estrutura de Pastas

```
dungeon_rpg/
│
├── main.py                  # Ponto de entrada — inicia o pygame e o Game
├── setup_project.py         # Gerador interativo de arquivos do projeto
├── requirements.txt         # Dependencias Python (apenas pygame-ce)
├── README.md                # Documentacao rapida
├── ARQUITETURA.md           # Este arquivo
│
├── assets/                  # Todos os recursos graficos e sonoros
│   ├── images/
│   │   ├── backgrounds/     # Fundos das cenas (menu, batalha)
│   │   ├── sprites/
│   │   │   ├── player/      # Sprites por classe (warrior/, mage/, archer/)
│   │   │   ├── enemies/     # Sprites por inimigo (goblin/, skeleton/, etc.)
│   │   │   └── npcs/        # Sprites de personagens nao jogaveis
│   │   ├── tilesets/        # Folhas de tiles para o mapa da masmorra
│   │   ├── items/           # Icones de equipamentos e consumiveis
│   │   ├── ui/              # Elementos graficos de interface (frames, botoes)
│   │   └── effects/         # Animacoes de efeitos (fogo, gelo, impacto)
│   ├── sounds/              # Efeitos sonoros e musica de fundo (.ogg/.wav)
│   └── fonts/               # Fontes TTF usadas na interface
│
├── src/                     # Codigo-fonte do jogo
│   ├── core/
│   │   ├── settings.py      # Constantes globais (resolucao, FPS, cores, caminhos)
│   │   ├── game.py          # Classe Game: inicializa pygame e roda o loop
│   │   └── scene_manager.py # Pilha de cenas com push/pop/troca
│   │
│   ├── scenes/              # Uma classe por tela do jogo
│   │   ├── main_menu.py     # Tela inicial (Novo Jogo, Continuar, Sair)
│   │   ├── character_creation.py  # Escolha de nome e classe do heroi
│   │   ├── dungeon_map.py   # Exploracao do mapa 2D com tiles
│   │   └── battle.py        # Batalha por turnos
│   │
│   ├── entities/            # Objetos do mundo do jogo
│   │   ├── player.py        # Heroi do jogador com atributos e inventario
│   │   ├── enemy.py         # Inimigo com IA simples
│   │   └── npc.py           # Personagem nao jogavel (comerciante, etc.)
│   │
│   ├── systems/             # Logica reutilizavel independente de cena
│   │   ├── combat_system.py     # Calculos de turno, dano e condicao de fim
│   │   └── inventory_system.py  # Gerenciamento de itens e equipamentos
│   │
│   └── ui/                  # Componentes visuais reutilizaveis
│       ├── hud.py           # Barras de HP/mana durante o mapa
│       └── battle_ui.py     # Interface completa da tela de batalha
│
└── data/                    # Dados de jogo em JSON (facil de editar)
    ├── classes.json         # Stats e habilidades das 3 classes jogaveis
    ├── enemies.json         # Stats dos 3 inimigos comuns e 1 boss
    ├── items.json           # Armas, armaduras, amuletos e pocoes
    └── npcs.json            # Personagens nao jogaveis (vazio — em construcao)
```

---

## Modulos em Detalhe

### src/core/

| Arquivo | Responsabilidade |
|---|---|
| `settings.py` | Unica fonte de verdade para constantes. Altere aqui para mudar resolucao, FPS ou caminhos de assets sem tocar em outros arquivos. |
| `game.py` | Inicializa o pygame, cria a janela e roda o loop `while running`. Delega logica para a cena ativa via `SceneManager`. |
| `scene_manager.py` | Pilha de cenas. `trocar_cena()` descarta a atual; `empurrar_cena()` preserva a anterior (util para menus de pausa). |

### src/scenes/

Cada cena implementa tres metodos padrao:

```python
def tratar_eventos(self, eventos): ...  # inputs do teclado/mouse
def atualizar(self):              ...  # logica do frame (fisica, IA, timers)
def desenhar(self, tela):         ...  # renderizacao na superficie pygame
```

| Cena | Quando e usada |
|---|---|
| `MainMenu` | Tela inicial. Transicao para `CharacterCreation` ou carrega save. |
| `CharacterCreation` | Digitacao de nome + selecao de classe. Cria instancia de `Player`. |
| `DungeonMap` | Exploracao livre. A cada N passos sorteia inimigo → troca para `Battle`. |
| `Battle` | Combate por turnos. Usa `CombatSystem` para logica e `BattleUI` para visual. |

### src/entities/

- **Player**: carrega atributos do `classes.json` na criacao. Metodos `ganhar_experiencia` e `subir_nivel` controlam a progressao.
- **Enemy**: instanciado com um `id` (ex: `"goblin"`), carrega stats do `enemies.json`. Metodo `escolher_acao` implementa IA simples.
- **NPC**: nao participa de batalhas. Exibe dialogos sequenciais e, se `tipo == "comerciante"`, pode abrir loja.

### src/systems/

Os sistemas sao **stateless em relacao as cenas**: recebem entidades como parametro, processam e retornam resultados. Isso facilita testes unitarios futuros.

**CombatSystem** — fluxo basico planejado:
```
iniciar_batalha()
  ↓
loop de turnos:
  ├── jogador escolhe acao (Battle.tratar_eventos)
  ├── calcular_dano(atacante, defensor, habilidade)
  ├── aplicar dano
  ├── verificar_fim_batalha()
  │     ├── inimigo HP = 0 → vitoria → jogador ganha XP
  │     └── jogador HP = 0 → derrota → voltar ao menu
  └── trocar turno (velocidade determina quem age primeiro)
```

**InventorySystem** — regras planejadas:
- Capacidade maxima: 20 slots.
- Equipamentos: 1 arma + 1 armadura + 1 amuleto (slots separados).
- Consumiveis (pocoes): usados em batalha ou fora dela; somem apos uso.

### src/ui/

- **HUD**: sobreposto ao `DungeonMap`. Leve — apenas le atributos do `Player` e os renderiza.
- **BattleUI**: componente maior. Gerencia o menu de 4 opcoes, submenus de habilidades/itens e o log de texto rolavel com os eventos do combate.

---

## Fluxo de Dados — Diagrama de Sequencia

```
Jogador inicia o jogo
       │
       ▼
   main.py
   Game.inicializar()
       │
       ▼
   SceneManager.trocar_cena(MainMenu)
       │
  [escolhe Novo Jogo]
       │
       ▼
   SceneManager.trocar_cena(CharacterCreation)
       │
  [digita nome, escolhe Guerreiro]
       │
   Player("Aragorn", "warrior")
   player.carregar_da_classe(classes_json["warrior"])
       │
       ▼
   SceneManager.trocar_cena(DungeonMap)
       │
  [anda pelo mapa, passos > limite]
       │
   Enemy("goblin").carregar_dados(enemies_json)
       │
       ▼
   SceneManager.trocar_cena(Battle(player, enemy))
       │
   Battle.iniciar(player, enemy)
   CombatSystem.iniciar_batalha(player, enemy)
       │
  [jogador escolhe "Atacar"]
       │
   CombatSystem.calcular_dano(player, enemy, None)
   enemy.hp -= dano
   BattleUI.adicionar_mensagem("Aragorn causou 12 de dano!")
       │
  [enemy.hp <= 0]
       │
   CombatSystem.resultado = "vitoria"
   player.ganhar_experiencia(15)
       │
       ▼
   SceneManager.trocar_cena(DungeonMap)  ← retorna ao mapa
```

---

## Dados JSON — Estrutura e Uso

Os arquivos em `data/` servem como **banco de dados do jogo**. Sao carregados
com `json.load()` e transformados em instancias de entidades em tempo de execucao.

Isso permite ajustar balanceamento de stats sem recompilar o jogo.

### Exemplo: carregar um inimigo

```python
import json
from src.entities.enemy import Enemy

with open("data/enemies.json", encoding="utf-8") as f:
    dados = json.load(f)

# Procurar inimigo pelo id
for inimigo_dict in dados["inimigos"]:
    if inimigo_dict["id"] == "goblin":
        goblin = Enemy("goblin")
        goblin.carregar_dados(inimigo_dict)
        break
```

### Campos dos JSONs

**classes.json**: `id`, `nome`, `hp`, `mana`, `ataque`, `defesa`, `velocidade`, `habilidades[]`, `sprite_pasta`

**enemies.json**: todos os campos de classes + `hp_max`, `experiencia`, `ouro`, `eh_boss`

**items.json**: `id`, `nome`, `tipo` (arma/armadura/amuleto/consumivel), `bonus_ataque`, `bonus_defesa`, `preco`, `descricao`. Consumiveis trocam `bonus_*` por `efeito` e `valor`.

---

## Convencoes de Codigo

| Convencao | Regra |
|---|---|
| Idioma | Nomes de variaveis e comentarios em portugues |
| Classes | PascalCase (`Player`, `CombatSystem`) |
| Metodos/variaveis | snake_case (`calcular_dano`, `hp_max`) |
| Constantes | UPPER_SNAKE_CASE (`SCREEN_WIDTH`, `FPS`) |
| Arquivos | snake_case (`combat_system.py`, `battle_ui.py`) |
| TODOs | Marcados com `# TODO: descricao` para facil busca |

---

## Como Expandir o Projeto

### Adicionar novo inimigo
1. Inserir entrada em `data/enemies.json` com novo `id` e stats.
2. Adicionar sprites em `assets/images/sprites/enemies/<id>/`.
3. Nenhuma alteracao de codigo necessaria se `Enemy.carregar_dados()` estiver implementado.

### Adicionar nova classe jogavel
1. Inserir entrada em `data/classes.json`.
2. Adicionar sprites em `assets/images/sprites/player/<id>/`.
3. Atualizar a lista `self.classes_disponiveis` em `CharacterCreation`.

### Adicionar novo item
1. Inserir entrada em `data/items.json` com tipo e stats.
2. Adicionar icone em `assets/images/items/`.

### Adicionar nova cena
1. Criar `src/scenes/nova_cena.py` com os tres metodos padrao.
2. Registrar no `SceneManager` via `trocar_cena()` ou `empurrar_cena()`.

### Adicionar sistema de salvar/carregar
- Serializar `Player` e posicao no mapa para um arquivo JSON em `data/saves/`.
- Carregar no `MainMenu` quando o jogador escolher "Continuar".

---

## Dependencias

| Pacote | Versao minima | Motivo |
|---|---|---|
| `pygame-ce` | 2.4.0 | Janela, eventos, renderizacao 2D, som |
| Python stdlib | 3.10 | `os`, `pathlib`, `json`, `sys`, `random` |

Instale com: `pip install -r requirements.txt`
