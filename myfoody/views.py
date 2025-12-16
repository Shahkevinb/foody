from django.shortcuts import render , redirect
from django.contrib import auth
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Product, Category
# from .models import Product
# Create your views here.

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def blog(request):
    return render(request,'blog.html')

def contact(request):
    return render(request,'contact.html')

def feature(request):
    return render(request,'feature.html')

# def product(request):
#     return render(request,'product.html')
def product_page(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'product.html', {
        'products': products,
        'categories': categories
    })

def testimonial(request):
    return render(request,'testimonial.html')

# login logic 
def login(request):
    if request.method == 'POST':
        un = request.POST['uname']
        p1 = request.POST['pass1']
        print(un,p1)
        user = auth.authenticate(username=un, password=p1)

        if user is not None:
            auth.login(request, user)
            print("Login successful!")
            messages.success(request,f'login successful welcome {user.username}')
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password!") 
            print("Invalid username or password!")
            return redirect('/login/')

    return render(request, 'login.html')
# logout logic 

def logout(request):
    auth.logout(request)
    print('Logout Successfully...!')
    return redirect('/')

# registration logic 

# from django.contrib.auth.models import User

def register(request):
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        uname = request.POST['uname']
        p1 = request.POST['pass1']
        p2 = request.POST['pass2']

        if p1 != p2:
            print("Passwords do not match")
            return redirect('/register/')

        if User.objects.filter(username=uname).exists():
            print("Username already exists")
            return redirect('/register/')

        if User.objects.filter(email=email).exists():
            print("Email already exists")
            return redirect('/register/')

        user = User.objects.create_user(
            username=uname,
            password=p1,
            email=email,
            first_name=fname,
            last_name=lname,     
        )
        user.save()

        print("User registered successfully")
        return redirect('/login/')
    return render(request, 'register.html')


#addition 
# from .models import Cart

# def add_to_cart(request, product_id):
#     if not request.user.is_authenticated:
#         return redirect('/login/')

#     product = Product.objects.get(id=product_id)

#     cart_item, created = Cart.objects.get_or_create(
#         user=request.user,
#         product=product
#     )

#     if not created:
#         cart_item.quantity += 1
#         cart_item.save()

#     return redirect('/cart/')



from django.shortcuts import render, redirect
from .models import Product

# ---------------- ADD TO CART ----------------
def add_to_cart(request, product_id):
    cart = request.session.get('cart')

    if not cart:
        cart = {}

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] = cart[product_id] + 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


# ---------------- CART PAGE ----------------
def cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=int(pid))
        subtotal = product.price * qty
        total += subtotal

        items.append({
            'product': product,
            'qty': qty,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


# ---------------- UPDATE CART (+ / -) ----------------
def update_cart(request, product_id, action):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        if action == 'plus':
            cart[product_id] += 1
        elif action == 'minus':
            cart[product_id] -= 1
            if cart[product_id] <= 0:
                del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


# ---------------- REMOVE ITEM ----------------
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


# ---------------- PLACE ORDER ----------------
def place_order(request):
    request.session['cart'] = {}
    request.session.modified = True
    return render(request, 'order_success.html')



# ---------------- PAYMENT ----------------
def payment(request):
    return render(request, 'payment.html')




# # remove_from_cart 
# def remove_from_cart(request, product_id):
#     cart = request.session.get('cart', {})

#     if str(product_id) in cart:
#         del cart[str(product_id)]

#     request.session['cart'] = cart
#     return redirect('cart')
