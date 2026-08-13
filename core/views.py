from django.shortcuts import render
from products.models import Product, Flavor
from .models import HeroBanner


MARQUEE_WORDS = [
    'Handcrafted', 'Freshly Baked', 'Made with Love', 'Custom Cakes',
    'Birthday Confections', 'Premium Quality', 'Order Online',
]


def home(request):
    banner = HeroBanner.objects.filter(is_active=True).order_by('-id').first()

    active = Product.objects.filter(is_active=True)
    with_image = list(active.exclude(image='').order_by('-is_featured', '-updated_at')[:3])
    without_image = list(active.filter(image='').order_by('-is_featured', '-updated_at')[:3])
    featured_products = with_image + without_image

    flavors = list(Flavor.objects.values_list('name', flat=True)[:6])
    if not flavors:
        flavors = ['Red Velvet', 'Vanilla Bean', 'Chocolate Dream']

    return render(request, 'core/home.html', {
        'banner': banner,
        'featured_products': featured_products,
        'flavors': flavors,
        'marquee_words': MARQUEE_WORDS,
    })