#!/usr/bin/env python3

from character import Character


class UI:
    def __init__(self, character01: Character, character02: Character) -> None:
        self._character01 = character01
        self._character02 = character02

        print("--- Fight ---")
        print(f"Player one: {self._character01.name}")
        print(f"Player two: {self._character02.name}")

    def fight_round(self) -> None:
        self._character01.attack(self._character02)
        self._character02.attack(self._character01)
        print(self._character01.health)
        print(self._character02.health)
