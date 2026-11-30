import sys
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "game_collection.settings")
django.setup()

from games.models import Genre, Game

# Створюємо жанри
rpg, _ = Genre.objects.get_or_create(name="RPG")
action, _ = Genre.objects.get_or_create(name="Action")
adventure, _ = Genre.objects.get_or_create(name="Adventure")
sandbox, _ = Genre.objects.get_or_create(name="Sandbox")
strategy, _ = Genre.objects.get_or_create(name="Strategy")

# Створюємо ігри
game1, _ = Game.objects.get_or_create(
    title="Minecraft",
    release_year=2011,
    rating=9.0,
)
game1.genres.add(sandbox, adventure)

game2, _ = Game.objects.get_or_create(
    title="The Witcher 3",
    release_year=2015,
    rating=9.5,
)
game2.genres.add(rpg, action)

game3, _ = Game.objects.get_or_create(
    title="Red Dead Redemption 2",
    release_year=2018,
    rating=9.7,
)
game3.genres.add(action, adventure)

game4, _ = Game.objects.get_or_create(
    title="Civilization VI",
    release_year=2016,
    rating=8.8,
)
game4.genres.add(strategy)

# Виводимо всі ігри
for game in Game.objects.all():
    genres_list = ", ".join(g.name for g in game.genres.all())
    print(f"{game.title} ({game.release_year}) - рейтинг: {game.rating}, жанри: {genres_list}")
