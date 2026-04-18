from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import JsonResponse
from .models import Product, Cart, CartItem, Order, OrderItem

def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        session_id = request.session.session_key
        if not session_id:
            request.session.create()
            session_id = request.session.session_key
        cart, created = Cart.objects.get_or_create(session_id=session_id)
    return cart

def home(request):
    products = Product.objects.all()
    cart = get_or_create_cart(request)
    cart_count = sum(item.quantity for item in cart.items.all())
    
    context = {
        'products': products,
        'cart_count': cart_count,
    }
    return render(request, 'index.html', context)

def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        cart = get_or_create_cart(request)
        
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
            
        cart_count = sum(item.quantity for item in cart.items.all())
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'cart_count': cart_count})
            
    return redirect('home')

def view_cart(request):
    cart = get_or_create_cart(request)
    cart_items = cart.items.all()
    total = sum(item.total_price for item in cart_items)
    cart_count = sum(item.quantity for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'cart_count': cart_count,
    }
    return render(request, 'cart.html', context)

def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    return redirect('view_cart')

def checkout(request):
    cart = get_or_create_cart(request)
    cart_items = cart.items.all()
    total = sum(item.total_price for item in cart_items)
    
    if request.method == 'POST':
        # Dummy checkout logic
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            total_price=total,
            shipping_address=request.POST.get('address', 'Unknown')
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price,
                quantity=item.quantity
            )
        # Clear cart
        cart.items.all().delete()
        return render(request, 'checkout_success.html', {'order': order})

    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'checkout.html', context)

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

