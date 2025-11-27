from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Product

def home(request):
    """Página de inicio"""
    return render(request, 'catalog/home.html')

def product_list(request):
    """Página de catálogo - muestra 5 productos"""
    products = Product.objects.all()[:5]  # Solo los primeros 5 productos
    context = {
        'products': products
    }
    return render(request, 'catalog/product_list.html', context)

def product_detail(request, pk):
    """Página de detalle de producto"""
    product = get_object_or_404(Product, pk=pk)
    context = {
        'product': product
    }
    return render(request, 'catalog/product_detail.html', context)