#!/usr/bin/env python3
from random import randint


class Character:
    name = ""
    max_health = 10
    health = max_health
    vitality = 0
    strength = 0

    # inventory
    # helmet
    # weapon
    # shield
    def __init__(self, name: str, vitality: int, strength: int) -> None:
        self.name = name
        self.vitality = vitality
        self.strength = strength

        self.vitality = randint(1, 4)
        self.strength = randint(2, 8)

    def attack(self, defender: "Character") -> None:
        damage = self.strength

        defender.passive_defend(damage)

    # when player is attacked without chosen defend option
    def passive_defend(self, damage: int) -> int:
        self.health = damage - self.vitality

        return self.health

    # when player choose defend as his turn
    def active_defend(self):
        pass

    def use_an_item(self):
        pass

    # informationl methods
    def return_all_player_stats(self):
        pass

    def get_name()
