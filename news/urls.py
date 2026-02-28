from django.urls import path
from . import  views

urlpatterns = [
    path('', views.index, name='index'),
    path('news/all', views.all_news, name='all_news'),
    path('news/read/<int:pk>/', views.read_news, name='read_news'),
    path('search/news', views.search, name='search'),
    path('search/news/results', views.search_results, name='search_results'),
    path('news/categories/<int:pk>/', views.news_by_category, name='news_by_category'),
]