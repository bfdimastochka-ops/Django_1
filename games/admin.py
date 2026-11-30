from django.contrib import admin

from .models import Game, Genre


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_year', 'rating')
    list_filter = ('genres', 'release_year')
    search_fields = ('title',)
    filter_horizontal = ('genres',)
