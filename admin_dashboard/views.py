from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Count, Sum
from django.core.paginator import Paginator
from products.models import Product, Flavor
from orders.models import Order, OrderItem
from .decorators import staff_required
from .forms import ProductForm, FlavorForm, HeroBannerForm
from core.models import HeroBanner


@staff_required
def dashboard(request):
    """Admin dashboard with statistics and quick links"""
    # Get statistics
    total_products = Product.objects.count()
    active_products = Product.objects.filter(is_active=True).count()
    total_flavors = Flavor.objects.count()
    total_orders = Order.objects.count()
    recent_orders = Order.objects.all()[:5]
    
    context = {
        'total_products': total_products,
        'active_products': active_products,
        'total_flavors': total_flavors,
        'total_orders': total_orders,
        'recent_orders': recent_orders,
    }
    return render(request, 'admin_dashboard/dashboard.html', context)


@staff_required
def product_list(request):
    """List all products with search and filter"""
    products = Product.objects.all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Filter by category
    category = request.GET.get('category', '')
    if category:
        products = products.filter(category=category)
    
    # Filter by active status
    is_active = request.GET.get('is_active', '')
    if is_active:
        products = products.filter(is_active=is_active == 'true')
    
    # Pagination
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'category': category,
        'is_active': is_active,
        'categories': Product.CATEGORY_CHOICES,
    }
    return render(request, 'admin_dashboard/product_list.html', context)


@staff_required
def product_create(request):
    """Create a new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" created successfully!')
            return redirect('admin_dashboard:product_list')
    else:
        form = ProductForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'admin_dashboard/product_form.html', context)


@staff_required
def product_edit(request, pk):
    """Edit an existing product"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" updated successfully!')
            return redirect('admin_dashboard:product_list')
    else:
        form = ProductForm(instance=product)
    
    context = {'form': form, 'action': 'Edit', 'product': product}
    return render(request, 'admin_dashboard/product_form.html', context)


@staff_required
def product_delete(request, pk):
    """Delete a product"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" deleted successfully!')
        return redirect('admin_dashboard:product_list')
    
    context = {'product': product}
    return render(request, 'admin_dashboard/product_delete_confirm.html', context)


@staff_required
def product_toggle_active(request, pk):
    """Toggle product active status"""
    product = get_object_or_404(Product, pk=pk)
    product.is_active = not product.is_active
    product.save()
    
    status = 'activated' if product.is_active else 'deactivated'
    messages.success(request, f'Product "{product.name}" {status} successfully!')
    return redirect('admin_dashboard:product_list')


@staff_required
def flavor_list(request):
    """List all flavors"""
    flavors = Flavor.objects.all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        flavors = flavors.filter(name__icontains=search_query)
    
    context = {
        'flavors': flavors,
        'search_query': search_query,
    }
    return render(request, 'admin_dashboard/flavor_list.html', context)


@staff_required
def flavor_create(request):
    """Create a new flavor"""
    if request.method == 'POST':
        form = FlavorForm(request.POST)
        if form.is_valid():
            flavor = form.save()
            messages.success(request, f'Flavor "{flavor.name}" created successfully!')
            return redirect('admin_dashboard:flavor_list')
    else:
        form = FlavorForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'admin_dashboard/flavor_form.html', context)


@staff_required
def flavor_edit(request, pk):
    """Edit an existing flavor"""
    flavor = get_object_or_404(Flavor, pk=pk)
    
    if request.method == 'POST':
        form = FlavorForm(request.POST, instance=flavor)
        if form.is_valid():
            flavor = form.save()
            messages.success(request, f'Flavor "{flavor.name}" updated successfully!')
            return redirect('admin_dashboard:flavor_list')
    else:
        form = FlavorForm(instance=flavor)
    
    context = {'form': form, 'action': 'Edit', 'flavor': flavor}
    return render(request, 'admin_dashboard/flavor_form.html', context)


@staff_required
def flavor_delete(request, pk):
    """Delete a flavor"""
    flavor = get_object_or_404(Flavor, pk=pk)
    
    if request.method == 'POST':
        flavor_name = flavor.name
        flavor.delete()
        messages.success(request, f'Flavor "{flavor_name}" deleted successfully!')
        return redirect('admin_dashboard:flavor_list')
    
    context = {'flavor': flavor}
    return render(request, 'admin_dashboard/flavor_delete_confirm.html', context)


@staff_required
def hero_list(request):
    """List all hero banners"""
    banners = HeroBanner.objects.all()
    context = {'banners': banners}
    return render(request, 'admin_dashboard/hero_list.html', context)


@staff_required
def hero_create(request):
    """Create a new hero banner"""
    if request.method == 'POST':
        form = HeroBannerForm(request.POST, request.FILES)
        if form.is_valid():
            banner = form.save()
            messages.success(request, f'Hero banner "{banner.headline}" created successfully!')
            return redirect('admin_dashboard:hero_list')
    else:
        form = HeroBannerForm()

    context = {'form': form, 'action': 'Create'}
    return render(request, 'admin_dashboard/hero_form.html', context)


@staff_required
def hero_edit(request, pk):
    """Edit an existing hero banner"""
    banner = get_object_or_404(HeroBanner, pk=pk)

    if request.method == 'POST':
        form = HeroBannerForm(request.POST, request.FILES, instance=banner)
        if form.is_valid():
            banner = form.save()
            messages.success(request, f'Hero banner "{banner.headline}" updated successfully!')
            return redirect('admin_dashboard:hero_list')
    else:
        form = HeroBannerForm(instance=banner)

    context = {'form': form, 'action': 'Edit', 'banner': banner}
    return render(request, 'admin_dashboard/hero_form.html', context)


@staff_required
def hero_delete(request, pk):
    """Delete a hero banner"""
    banner = get_object_or_404(HeroBanner, pk=pk)

    if request.method == 'POST':
        headline = banner.headline
        banner.delete()
        messages.success(request, f'Hero banner "{headline}" deleted successfully!')
        return redirect('admin_dashboard:hero_list')

    context = {'banner': banner}
    return render(request, 'admin_dashboard/hero_delete_confirm.html', context)


@staff_required
def hero_toggle_active(request, pk):
    """Toggle hero banner active status"""
    banner = get_object_or_404(HeroBanner, pk=pk)
    banner.is_active = not banner.is_active
    banner.save()

    status = 'activated' if banner.is_active else 'deactivated'
    messages.success(request, f'Hero banner "{banner.headline}" {status} successfully!')
    return redirect('admin_dashboard:hero_list')


@staff_required
def order_list(request):
    """List all orders with filters"""
    orders = Order.objects.all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        orders = orders.filter(
            Q(customer_name__icontains=search_query) |
            Q(phone_number__icontains=search_query)
        )
    
    # Filter by date
    date_from = request.GET.get('date_from', '')
    date_to = request.GET.get('date_to', '')
    if date_from:
        orders = orders.filter(delivery_date__gte=date_from)
    if date_to:
        orders = orders.filter(delivery_date__lte=date_to)
    
    # Pagination
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'admin_dashboard/order_list.html', context)


@staff_required
def order_approve_payment(request, pk):
    """Approve an order's payment after confirming the transfer"""
    order = get_object_or_404(Order, pk=pk)
    if order.status == 'pending':
        order.status = 'paid'
        order.save()
        messages.success(request, f'Order #{order.id} payment approved! Status set to "Payment Confirmed".')
    else:
        messages.warning(request, f'Order #{order.id} does not need payment approval (current status: {order.get_status_display()}).')
    return redirect('admin_dashboard:order_detail', pk=pk)


@staff_required
def order_detail(request, pk):
    """View order details"""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            messages.success(request, f'Order #{order.id} status updated to {order.get_status_display()}!')
            return redirect('admin_dashboard:order_detail', pk=pk)
    
    context = {'order': order, 'status_choices': Order.STATUS_CHOICES}
    return render(request, 'admin_dashboard/order_detail.html', context)
