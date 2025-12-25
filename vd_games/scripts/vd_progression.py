#!/usr/bin/env python3
import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from vd_games.games.progression import generate_round, RULES
from vd_games import engine


class GameModule:
    pass

game_module = GameModule()
game_module.generate_round = generate_round
game_module.RULES = RULES

def main():
    engine.run_game(game_module)

if __name__ == "__main__":
    main()