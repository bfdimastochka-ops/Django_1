import os
import sys
from decimal import Decimal

import django

sys.dont_write_bytecode = True
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "game_collection.settings")
django.setup()

from games.models import Game, Genre  # noqa: E402


def populate_collection() -> None:
    genre_names = [
        "RPG",
        "Action",
        "Adventure",
        "Open World",
        "Strategy",
        "Indie",
        "Sandbox",
    ]

    genres: dict[str, Genre] = {}
    for name in genre_names:
        genre, _ = Genre.objects.get_or_create(name=name)
        genres[name] = genre

    sample_games = [
        {
            "title": "The Witcher 3: Wild Hunt",
            "release_year": 2015,
            "rating": Decimal("9.5"),
            "genres": ["RPG", "Action", "Open World"],
        },
        {
            "title": "Minecraft",
            "release_year": 2011,
            "rating": Decimal("9.0"),
            "genres": ["Sandbox", "Adventure", "Indie"],
        },
        {
            "title": "Red Dead Redemption 2",
            "release_year": 2018,
            "rating": Decimal("9.7"),
            "genres": ["Action", "Adventure", "Open World"],
        },
        {
            "title": "Hollow Knight",
            "release_year": 2017,
            "rating": Decimal("9.2"),
            "genres": ["Action", "Adventure", "Indie"],
        },
        {
            "title": "Civilization VI",
            "release_year": 2016,
            "rating": Decimal("8.8"),
            "genres": ["Strategy"],
        },
    ]

    for item in sample_games:
        game, _ = Game.objects.get_or_create(
            title=item["title"],
            defaults={
                "release_year": item["release_year"],
                "rating": item["rating"],
            },
        )
        game.genres.set([genres[name] for name in item["genres"]])

    print("Жанри у базі даних:")
    for genre in Genre.objects.all():
        print(f" - {genre.name} (ігор: {genre.games.count()})")

    print("\nІгри у колекції:")
    for game in Game.objects.prefetch_related("genres").all():
        genre_list = ", ".join(g.name for g in game.genres.all())
        print(f" - {game.title} ({game.release_year}) | Рейтинг: {game.rating} | Жанри: {genre_list}")


if __name__ == "__main__":
    populate_collection()
