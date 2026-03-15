from django.shortcuts import render, get_object_or_404
from .models import Category, Product, ProductImage

def index(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    context = {
        'categories': categories,
        'products': products
    }
    return render(request, 'index.html', context)

def product_by_cotegory(request, slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    context = {
        'categories':categories,
        'category':category,
        'products':products,
    }
    return render(request, 'index.html', context)


def product_detail(request, id):
    product= get_object_or_404(Product, id=id)
    context = {
        'product':product
    }
    return render(request, 'single.html', context)