from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.conf import settings
from .forms import OrderForm
from .models import Order, OrderItem
from products.models import Product, Flavor
import urllib.parse

def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        
        # Get cart data from session
        cart = request.session.get('cart', {})
        
        if form.is_valid() and cart:
            order = form.save()
            
            # Create order items from cart
            for item_key, item_data in cart.items():
                product = Product.objects.get(id=item_data['product_id'])
                flavor = Flavor.objects.get(id=item_data['flavor_id'])
                
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    flavor=flavor,
                    quantity=item_data['quantity'],
                    price=item_data['price'],
                    size=item_data.get('size', ''),
                    special_instructions=item_data.get('instructions', '')
                )
            
            # Clear cart
            request.session['cart'] = {}
            
            # Redirect to WhatsApp
            return redirect('order_whatsapp', order_id=order.id)
    else:
        form = OrderForm()
    
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for item_data in cart.values():
        product = Product.objects.get(id=item_data['product_id'])
        flavor = Flavor.objects.get(id=item_data['flavor_id'])
        subtotal = float(item_data['price']) * item_data['quantity']
        total += subtotal
        
        cart_items.append({
            'product': product,
            'flavor': flavor,
            'quantity': item_data['quantity'],
            'price': item_data['price'],
            'size': item_data.get('size', ''),
            'subtotal': subtotal
        })
    
    return render(request, 'orders/create_order.html', {
        'form': form,
        'cart_items': cart_items,
        'total': total
    })

def order_whatsapp(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Payment account details to display to the customer
    payment_info = {
        'bank_name': getattr(settings, 'PAYMENT_BANK_NAME', ''),
        'account_name': getattr(settings, 'PAYMENT_ACCOUNT_NAME', ''),
        'account_number': getattr(settings, 'PAYMENT_ACCOUNT_NUMBER', ''),
        'amount': order.get_total(),
    }

    # Build WhatsApp message to notify / confirm payment for the order
    message = f"Hello Mena's Cakes 👋\n\n"
    message += f"I just placed Order #{order.id} for ₦{order.get_total()}.\n"
    message += f"I wish to complete my payment.\n\n"
    message += f"Order Details:\n"
    message += f"Order #: {order.id}\n"
    message += f"Amount: ₦{order.get_total()}\n\n"

    for item in order.items.all():
        message += f"- {item.product.name}\n"
        message += f"  Flavor: {item.flavor.name}\n"
        if item.size:
            message += f"  Size: {item.size}\n"
        message += f"  Qty: {item.quantity} × ₦{item.price}\n"
        if item.special_instructions:
            message += f"  Note: {item.special_instructions}\n"
        message += "\n"

    message += f"Delivery Name: {order.customer_name}\n"
    message += f"Phone: {order.phone_number}\n"
    message += f"Delivery Address: {order.address}\n"
    message += f"Delivery Date: {order.delivery_date.strftime('%d %b %Y')}\n"

    if order.notes:
        message += f"\nSpecial Instructions:\n{order.notes}\n"

    message += f"\nI have paid the amount. Please confirm my payment."

    # Encode message for URL
    encoded_message = urllib.parse.quote(message)
    # Sanitize WhatsApp number (remove +, spaces, etc. as per wa.me docs)
    raw_number = getattr(settings, 'WHATSAPP_BUSINESS_NUMBER', '')
    clean_number = ''.join(filter(str.isdigit, str(raw_number)))

    whatsapp_url = f"https://wa.me/{clean_number}?text={encoded_message}"

    return render(request, 'orders/order_whatsapp.html', {
        'order': order,
        'whatsapp_url': whatsapp_url,
        'payment': payment_info,
    })

def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        
        flavor_id = request.POST.get('flavor')
        quantity = int(request.POST.get('quantity', 1))
        size = request.POST.get('size', '')
        instructions = request.POST.get('instructions', '')
        
        cart = request.session.get('cart', {})
        
        # Create unique key for cart item
        cart_key = f"{product_id}_{flavor_id}_{size}"
        
        cart[cart_key] = {
            'product_id': product_id,
            'flavor_id': int(flavor_id),
            'quantity': quantity,
            'price': float(product.base_price),
            'size': size,
            'instructions': instructions
        }
        
        request.session['cart'] = cart
        request.session.modified = True
        
        return redirect('create_order')
    
    return redirect('product_detail', pk=product_id)

def remove_from_cart(request, cart_key):
    cart = request.session.get('cart', {})
    if cart_key in cart:
        del cart[cart_key]
        request.session['cart'] = cart
        request.session.modified = True
    return redirect('create_order')