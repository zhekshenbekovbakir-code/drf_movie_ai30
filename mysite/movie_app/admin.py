from django.contrib import admin
from .models import (Userprofile, Country, Genre,Directory,
                     Actor, Movie,MovieLanguage, MovieMoments, Review, Favorite)

class MovieLanguageInline(admin.TabularInline):
    model = MovieLanguage
    extra = 1

class MovieMomentsInline(admin.TabularInline):
    model = MovieMoments
    extra = 1


class MovieAdmin(admin.ModelAdmin):
    inlines = [MovieLanguageInline, MovieMomentsInline]








admin.site.register(Userprofile)
admin.site.register(Country)
admin.site.register(Genre)
admin.site.register(Directory)
admin.site.register(Actor)
admin.site.register(Movie, MovieAdmin)
admin.site.register(Review)
admin.site.register(Favorite)
