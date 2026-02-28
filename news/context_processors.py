from .models import Category, Post

def categories_processor(request):
    categories = Category.objects.all()
    return {
        'categories': categories
    }