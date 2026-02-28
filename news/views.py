from django.shortcuts import render, get_object_or_404
from .models import Category, Post, Adv
from django.db.models import Q
from django.db.models.functions import Lower

def index(request):
    hot_news = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('-created_at')[:4]
    advs = Adv.objects.all()[:4]
    context = {
        'hot_news': hot_news,
        'posts': posts,
        'advs': advs
    }
    return render(request, "index.html", context)

def all_news(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = Adv.objects.all()[:4]
    context = {
        'posts': posts,
        'advs': advs
    }
    return render(request, "all-news.html", context)

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.all().filter(category=category).order_by('-created_at')
    advs = Adv.objects.all()[:2]
    context = {
        'category': category,
        'posts': posts,
        'advs': advs
    }
    return render(request, "news-by-category.html", context)

def search(request):
    advs = Adv.objects.all()[:2]
    context = {
        'advs': advs
    }
    return render(request, "search.html", context)

def search_results(request):
    query = request.GET.get("q", "").strip().lower()
    advs = Adv.objects.all()[:2]
    results = []
    if query:
        results = Post.objects.annotate(
            title_low=Lower('title'),
            description_low=Lower('description')
        ).filter(
            Q(title_low__icontains=query.lower()) | Q(description_low__icontains=query.lower())
        )
    context = {
        'query': query,
        'results': results,
        'advs': advs
    }
    return render(request, "search-results.html", context)

def read_news(request, pk):
    post = get_object_or_404(Post, pk=pk)
    advs = Adv.objects.all()[:3]
    context = {
        'post': post,
        'advs': advs
    }
    return render(request, "read-news.html", context)
