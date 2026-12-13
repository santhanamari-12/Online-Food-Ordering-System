
from django.shortcuts import render, redirect
from .models import Order

def home(request):
    return render(request, 'foodapp/home.html')

def menu(request):
    return render(request, 'foodapp/menu.html')


def cart(request):
    cart_items = request.session.get('cart', [])

    total = sum(
        item.get('subtotal', item['price'] * item.get('quantity', 1))
        for item in cart_items
    )

    return render(request, 'foodapp/cart.html', {
        'cart_items': cart_items,
        'total': total
    })



def add_to_cart(request):
    if request.method == 'POST':
        food_name = request.POST.get('food_name')
        price = int(request.POST.get('price'))
        quantity = int(request.POST.get('quantity', 1))

        cart_items = request.session.get('cart', [])

        found = False

        for item in cart_items:
            if item['name'] == food_name:
                item['quantity'] = item.get('quantity', 1) + quantity
                item['subtotal'] = item['price'] * item['quantity']
                found = True
                break

        if not found:
            cart_items.append({
                'name': food_name,
                'price': price,
                'quantity': quantity,
                'subtotal': price * quantity
            })

        request.session['cart'] = cart_items

    return redirect('cart')



def remove_from_cart(request, item_index):
    cart_items = request.session.get('cart', [])

    if 0 <= item_index < len(cart_items):
        cart_items.pop(item_index)

    request.session['cart'] = cart_items

    return redirect('cart')


def clear_cart(request):
    request.session['cart'] = []
    return redirect('cart')


def checkout(request):
    cart_items = request.session.get('cart', [])

    if not cart_items:
        return redirect('cart')

    total = sum(
        item.get('subtotal', item['price'] * item.get('quantity', 1))
        for item in cart_items
    )

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        if customer_name and phone and address:
            Order.objects.create(
                customer_name=customer_name,
                phone=phone,
                address=address,
                total_amount=total
            )

            request.session['cart'] = []

            return render(request, 'foodapp/order_success.html', {
                'customer_name': customer_name,
                'total': total
            })

    return render(request, 'foodapp/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })


def order_history(request):
    orders = Order.objects.all().order_by('-order_date')

    return render(request, 'foodapp/order_history.html', {
        'orders': orders
    })



