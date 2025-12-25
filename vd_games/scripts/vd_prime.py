#!/usr/bin/env python3
from vd_games.games.prime import generate_round, RULES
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