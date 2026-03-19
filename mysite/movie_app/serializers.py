from django.template.defaulttags import comment
from rest_framework import serializers
from.models import (Userprofile, Country,
                    Directory, Genre, Actor, Movie,
                    MovieLanguage,MovieMoments,
                    Review, Favorite)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Userprofile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Userprofile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserprofileSerializers(serializers.ModelSerializer):
    class Meta:
        model = Userprofile
        fields = ['username']

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class DirectorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Directory
        fields = '__all__'

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'

class MovieListSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    genre = GenreSerializer(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_images',
                  'get_avg_rating','get_count_rating', 'release_date', 'country',
                  'genre']
    def get_avg_rating(self, obj):
            return obj.average_rating()
    def get_count_rating(self, obj):
        return obj.count_rating()


class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id', 'language_name', 'movie_video']

class MovieMomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id', 'Movie_moments']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserprofileSerializers()

    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True)
    directory = DirectorySerializer(many=True)
    genre = GenreSerializer(many=True)
    actor = ActorSerializer(many=True)
    MovieLanguage = MovieLanguageSerializer(many=True, read_only=True)
    Review = ReviewSerializer(many=True, read_only=True)
    MovieMoments = MovieMomentsSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id', 'status', 'movie_name', 'movie_images', 'movie_trailer','get_avg_rating',
                  'get_count_rating','release_date', 'country', 'directory',
                  'genre', 'type_quality', 'created_at', 'actor', 'MovieLanguage', 'Review', 'MovieMoments']

    def get_avg_rating(self, obj):
            return obj.average_rating()
    def get_count_rating(self, obj):
        return obj.count_rating()

