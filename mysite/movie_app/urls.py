from django.urls import path,include
from .views import (UserprofileViewSet, CountryViewSet, GenreViewSet,
                    DirectoryViewSet, ActorViewSet,
                    MovieListViewSet, MovieDetailViewSet , MovieLanguageViewSet, MovieMomentsViewSet,
                    ReviewViewSet, FavoriteViewSet, CustomLoginView, RegisterView, LoginSerializer, LogoutView)
from rest_framework import routers


router = routers.DefaultRouter()

router.register('user_profile', UserprofileViewSet, basename='user_profile')
router.register('country', CountryViewSet, basename='country')
router.register('genre', GenreViewSet, basename='genre')
router.register('director', DirectoryViewSet, basename='director')
router.register('actor', ActorViewSet, basename='actor')
router.register('movie_language', MovieLanguageViewSet, basename='movie_language')
router.register('movie_moments', MovieMomentsViewSet, basename='movie_moments')
router.register('review', ReviewViewSet, basename='review')
router.register('favorite', FavoriteViewSet, basename='favorite')

urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),


    path('movie/' , MovieListViewSet.as_view(), name='movie_list'),
    path( 'movie/<int:pk>/', MovieDetailViewSet.as_view(), name='movie_detail'),

]