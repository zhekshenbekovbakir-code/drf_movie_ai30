from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

STATUS_CHOICES = (
    ('pro', 'pro'),
    ('simple', 'simple')
    )

class Userprofile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='996')
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    status = models.CharField(choices=STATUS_CHOICES, default='simple', max_length=7)

class Country(models.Model):
    Country_name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.Country_name

class Directory(models.Model):
    Directory_name = models.CharField(max_length=100)
    biography = models.TextField(null=True, blank=True)
    directory_image = models.ImageField(upload_to='directory_images/')
    def __str__(self):
        return self.Directory_name

class Genre(models.Model):
    Genre_name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.Genre_name

class Actor(models.Model):
    Actor_name = models.CharField(max_length=100)
    actor_image = models.ImageField(upload_to='actor_images/')
    biography = models.TextField(null=True, blank=True)
    def __str__(self):
        return self.Actor_name

class Movie(models.Model):
    movie_name = models.CharField(max_length=200)
    movie_images = models.ImageField(upload_to='movie_images/')
    movie_trailer = models.FileField(upload_to='movie_trailers/')
    directory = models.ManyToManyField(Directory)
    country = models.ManyToManyField(Country)
    actor = models.ManyToManyField(Actor)
    genre = models.ManyToManyField(Genre)
    TYPE_QUALITY = (
    ('1080', '1080'),
    ('720', '720'),
    ('480', '480')
    )
    type_quality = models.CharField(choices=TYPE_QUALITY, max_length=4)
    time_movie = models.PositiveSmallIntegerField(default=0)
    desciption = models.TextField(null=True, blank=True)
    release_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=STATUS_CHOICES, default='simple', max_length=7)
    def __str__(self):
        return self.movie_name
    def get_avg_rating(self):
        reviews = self.Review.all()
        if reviews.exists():
            return round(sum([i.stars for i in reviews])/reviews.count(), 2)
        return 0

    def get_count_rating(self):
        reviews = self.Review.all()
        if reviews.exists():
            return reviews.count()
        return 0



class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='MovieLanguage')
    language_name = models.CharField(max_length=100)
    movie_video = models.FileField(upload_to='movie_videos/')
    def __str__(self):
        return f'{self.movie}: {self.language_name}'

class MovieMoments(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='MovieMoments')
    Movie_moments = models.ImageField(upload_to='movie_moments/')
    def __str__(self):
        return f'{self.movie}:'

class Review(models.Model):
    user = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='Review')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(default=0,
                                             choices=[(i, str(i)) for i in range(1, 6)],
                                             null=True, blank=True)
    def __str__(self):
        return f'{self.user}: {self.movie}: {self.stars}'

class Favorite(models.Model):
    user = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)
    def __str__(self):
        return f'{self.user}: {self.movie}'