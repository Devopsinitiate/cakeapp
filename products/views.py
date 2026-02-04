from django.shortcuts import render, get_object_or_404
from .models import Product

def product_list(request):
    category = request.GET.get('category')
    if category:
        products = Product.objects.filter(category=category, is_active=True)
    else:
        products = Product.objects.filter(is_active=True)
    
    categories = Product.CATEGORY_CHOICES
    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'selected_category': category
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    return render(request, 'products/product_detail.html', {'product': product})