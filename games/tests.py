from decimal import Decimal

from django.test import TestCase

from .models import Game, Genre


class GameCollectionModelTests(TestCase):
    def test_genre_and_game_many_to_many(self):
        rpg = Genre.objects.create(name="RPG")
        action = Genre.objects.create(name="Action")

        game = Game.objects.create(
            title="The Witcher 3: Wild Hunt",
            release_year=2015,
            rating=Decimal("9.5"),
        )
        game.genres.add(rpg, action)

        self.assertEqual(game.genres.count(), 2)
        self.assertIn(game, rpg.games.all())
        self.assertIn(game, action.games.all())
        self.assertEqual(str(rpg), "RPG")
        self.assertEqual(str(game), "The Witcher 3: Wild Hunt (2015) - 9.5")
