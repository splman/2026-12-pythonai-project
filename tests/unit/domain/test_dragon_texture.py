# pylint: disable=missing-module-docstring,missing-class-docstring
# pylint: disable=missing-function-docstring
import unittest

from hypothesis import given, strategies as st

from src.dragon import Dragon


class DragonTextureTestCase(unittest.TestCase):
    def test_alive_dragon_has_alive_texture(self):
        dragon = Dragon("Wawelski")
        dragon.health = 1
        self.assertEqual("img/dragon/alive.png", dragon.texture)

    def test_dead_dragon_has_dead_texture(self):
        dragon = Dragon("Wawelski")
        dragon.health = 0
        self.assertEqual("img/dragon/dead.png", dragon.texture)

    @given(health=st.integers(min_value=1))
    def test_positive_health_uses_alive_texture(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("img/dragon/alive.png", dragon.texture)

    @given(health=st.integers(max_value=0))
    def test_nonpositive_health_uses_dead_texture(self, health: int):
        dragon = Dragon("Wawelski")
        dragon.health = health
        self.assertEqual("img/dragon/dead.png", dragon.texture)
