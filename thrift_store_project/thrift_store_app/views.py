from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login,logout
from django.http import JsonResponse
from datetime import date as date, datetime as dt
from django.db.models import Q, Min, Max
from django.utils.timezone import now
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db.models import Sum


# Create your views here.
def index(request):
    products = Product.objects.all()

    for product in products:
        avg_rating = Review.objects.filter(order__product=product).aggregate(Avg('rating'))['rating__avg']
        product.avg_rating = round(avg_rating) if avg_rating else 0
    return render(request, 'index.html',{"products":products})
  

# def view_login(request):
#     return render(request,'login.html')

def user_logout(request):
    logout(request)
    return redirect('index')


def view_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']       
        
        user = authenticate(request, username=username, password=password) 
        if user is not None:
            if user.is_active:             
                auth_login(request, user)
                request.session['user_id'] = user.id             
                
                if user.is_superuser:
                    return redirect('admin_dashboard')  

                elif user.usertype == "Customer":
                    return redirect('customer_dashboard')
                
                elif user.usertype == "Seller":
                    return redirect('seller_dashboard')

                elif user.usertype == "Delivery Agent":
                    return redirect('delivery_dashboard') 
                
                elif user.usertype == "Support":
                    return redirect('support_dashboard') 
                
                else:
                    return redirect('login') 
                
            else:
                messages.error(request, 'Your account is inactive')
                return render(request, 'login.html')
            
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'login.html')
        
    return render(request, 'login.html')




def customer_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        password = request.POST['password']
        image = request.FILES.get('image')

        if Login.objects.filter(username=username).exists():
            messages.error(request, 'Username is already taken.')
            return redirect('customer_register')

        if Login.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use.')
            return redirect('customer_register')

        if Customer.objects.filter(phone=phone).exists():
            messages.error(request, 'Phone number is already registered.')
            return redirect('customer_register')

        login_user = Login.objects.create(
            username=username,
            usertype="Customer",
            email=email,
            viewpassword=password,
            is_active=1  
        )
        login_user.set_password(password)
        login_user.save()

        customer = Customer.objects.create(
            customer_id=login_user,
            username=username,
            name=name,
            email=email,
            phone=phone,
            address=address,
            image=image
        )
        customer.save()

        messages.success(request, 'Customer registered successfully')
        return redirect('customer_register')  

    return render(request, 'customer/customer_register.html')


def seller_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        password = request.POST['password']
        image = request.FILES.get('image')

        if Login.objects.filter(username=username).exists():
            messages.error(request, 'Username is already taken.')
            return redirect('seller_register')

        if Login.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use.')
            return redirect('seller_register')

        if Seller.objects.filter(phone=phone).exists():
            messages.error(request, 'Phone number is already registered.')
            return redirect('seller_register')

        login_user = Login.objects.create(
            username=username,
            usertype="Seller",
            email=email,
            viewpassword=password,
            is_active=False  
        )
        login_user.set_password(password)
        login_user.save()

        seller = Seller.objects.create(
            seller_id=login_user,
            username=username,
            name=name,
            email=email,
            phone=phone,
            address=address,
            image=image
        )
        seller.save()

        messages.success(request, 'Seller registered successfully! Waiting for admin approval.')
        return redirect('seller_register')  

    return render(request, 'seller/seller_register.html')


def delivery_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        password = request.POST['password']
        image = request.FILES.get('image')

        if Login.objects.filter(username=username).exists():
            messages.error(request, 'Username is already taken.')
            return redirect('delivery_register')

        if Login.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use.')
            return redirect('delivery_register')

        if Delivery_agent.objects.filter(phone=phone).exists():
            messages.error(request, 'Phone number is already registered.')
            return redirect('delivery_register')

        login_user = Login.objects.create(
            username=username,
            usertype="Delivery Agent",
            email=email,
            viewpassword=password,
            is_active=False  
        )
        login_user.set_password(password)
        login_user.save()

        delivery = Delivery_agent.objects.create(
            delivery_id=login_user,
            username=username,
            name=name,
            email=email,
            phone=phone,
            address=address,
            image=image
        )
        delivery.save()

        messages.success(request, 'Delivery Agent registered successfully! Waiting for admin approval.')
        return redirect('delivery_register')  
    return render(request, 'delivery/delivery_register.html')



def support_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        password = request.POST['password']
        image = request.FILES.get('image')

        if Login.objects.filter(username=username).exists():
            messages.error(request, 'Username is already taken.')
            return redirect('support_register')

        if Login.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use.')
            return redirect('support_register')

        if Support.objects.filter(phone=phone).exists():
            messages.error(request, 'Phone number is already registered.')
            return redirect('support_register')

        login_user = Login.objects.create(
            username=username,
            usertype="Support",
            email=email,
            viewpassword=password,
            is_active=False  
        )
        login_user.set_password(password)
        login_user.save()

        support = Support.objects.create(
            support_id=login_user,
            username=username,
            name=name,
            email=email,
            phone=phone,
            address=address,
            image=image
        )
        support.save()

        messages.success(request, 'Support Agent registered successfully! Waiting for admin approval.')
        return redirect('support_register')  

    return render(request, 'support/support_register.html')



@login_required
def admin_dashboard(request):
    total_customers = Customer.objects.filter(customer_id__is_active=True).count()
    total_sellers = Seller.objects.filter(seller_id__is_active=True).count()
    total_products = Product.objects.count()
    total_users = total_customers + total_sellers
    total_orders = Order.objects.count()
    total_revenue = Order.objects.filter(payment_verified=True).aggregate(total_revenue=models.Sum('total_amount'))['total_revenue'] or 0

    context = {
        'total_customers': total_customers,
        'total_sellers': total_sellers,
        'total_products': total_products,
        'total_revenue': total_revenue,
        'total_users': total_users,
        'total_orders': total_orders
    }
    return render(request, 'admin/admin_dashboard.html', context)

def support_dashboard(request):
    support_agent = Support.objects.get(support_id=request.user)

    pending_orders = Order.objects.filter(status='Pending').count()
    completed_orders = Order.objects.filter(status='Delivered').count()
    assigned_customers = Customer.objects.filter(support=support_agent).count()
    assigned_orders = Order.objects.filter(user__support=support_agent).count()

    context = {
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
        'assigned_customers': assigned_customers,
        'assigned_orders': assigned_orders,
    }
    return render(request, 'support/support_dashboard.html', context)

@login_required
def display_all_customers(request):
    customers= Customer.objects.all()
    return render(request, 'admin/display_all_customers.html', {'customers': customers})


@login_required
def display_all_sellers(request):
    sellers = Seller.objects.all()
    return render(request, 'admin/display_all_sellers.html', {'sellers': sellers})

@login_required
def display_all_delivery_agents(request):
    delivery_agents = Delivery_agent.objects.all()
    sellers = Seller.objects.all()
    return render(request, "admin/display_all_delivery_agents.html", {"delivery_agents": delivery_agents, "sellers": sellers})



def display_assigned_delivery_agents(request):
    seller = Seller.objects.get(seller_id=request.user)  
    delivery_agents = Delivery_agent.objects.filter(seller=seller)  

    return render(request, "seller/display_assigned_delivery_agents.html", {"delivery_agents": delivery_agents})



@login_required
def display_all_supports(request):
    supports = Support.objects.all()
    customers = Customer.objects.filter(customer_id__is_active=True)  # Fetch active customers
    return render(request, 'admin/display_all_supports.html', {'supports': supports, 'customers': customers})

@login_required
def assign_customer_to_support(request, support_id):
    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        if customer_id:
            support = Support.objects.get(id=support_id)
            customer = Customer.objects.get(id=customer_id)
            support.customer = customer
            support.save()
            # Optionally, send a success message or redirect
    return redirect('display_all_supports')



def assign_seller(request, delivery_agent_id):
    if request.method == "POST":
        delivery_agent = get_object_or_404(Delivery_agent, id=delivery_agent_id)
        seller_id = request.POST.get("seller_id")
        seller = get_object_or_404(Seller, id=seller_id)
        delivery_agent.seller = seller
        delivery_agent.save()
        return redirect("display_all_delivery_agents")



def approve_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    login_user = customer.customer_id  
    login_user.is_active = True  
    login_user.save()
    messages.success(request, f"User {customer.username} has been approved!")
    return redirect('display_all_customers')

def reject_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    login_user = customer.customer_id  
    customer.delete()
    login_user.delete()
    messages.success(request, f"User {customer.username} has been rejected and removed!")
    return redirect('display_all_customers')

def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    login_user = customer.customer_id  
    
    if login_user.is_active:  
        customer.delete()
        login_user.delete()
        messages.success(request, f"User {customer.username} has been deleted successfully!")
    else:
        messages.error(request, "You cannot delete a user who is not yet approved!")
    
    return redirect('display_all_customers')



def approve_delivery(request, delivery_id):
    delivery = get_object_or_404(Delivery_agent, id=delivery_id)
    login_user = delivery.delivery_id  
    login_user.is_active = True  
    login_user.save()
    messages.success(request, f"User {delivery.username} has been approved!")
    return redirect('display_all_delivery_agents')

def reject_delivery(request, delivery_id):
    delivery = get_object_or_404(Delivery_agent, id=delivery_id)
    login_user = delivery.customer_id  
    delivery.delete()
    login_user.delete()
    messages.success(request, f"User {delivery.username} has been rejected and removed!")
    return redirect('display_all_delivery_agents')

def delete_delivery(request, delivery_id):
    delivery = get_object_or_404(Delivery_agent, id=delivery_id)
    login_user = delivery.delivery_id  
    
    if login_user.is_active:  
        delivery.delete()
        login_user.delete()
        messages.success(request, f"User {delivery.username} has been deleted successfully!")
    else:
        messages.error(request, "You cannot delete a user who is not yet approved!")
    
    return redirect('display_all_delivery_agents')



def approve_seller(request, seller_id):
    seller = get_object_or_404(Seller, id=seller_id)
    login_user = seller.seller_id  
    login_user.is_active = True  
    login_user.save()
    messages.success(request, f"User {seller.username} has been approved!")
    return redirect('display_all_sellers')

def reject_seller(request, seller_id):
    seller = get_object_or_404(Seller, id=seller_id)
    login_user = seller.seller_id  
    seller.delete()
    login_user.delete()
    messages.success(request, f"User {seller.username} has been rejected and removed!")
    return redirect('display_all_sellers')

def delete_seller(request, seller_id):
    seller = get_object_or_404(Seller, id=seller_id)
    login_user = seller.seller_id  
    
    if login_user.is_active:  
        seller.delete()
        login_user.delete()
        messages.success(request, f"User {seller.username} has been deleted successfully!")
    else:
        messages.error(request, "You cannot delete a user who is not yet approved!")
    
    return redirect('display_all_sellers')




def approve_support(request, support_id):
    support = get_object_or_404(Support, id=support_id)
    login_user = support.support_id  
    login_user.is_active = True  
    login_user.save()
    messages.success(request, f"User {support.username} has been approved!")
    return redirect('display_all_supports')

def reject_support(request, support_id):
    support = get_object_or_404(Support, id=support_id)
    login_user = support.support_id  
    support.delete()
    login_user.delete()
    messages.success(request, f"User {support.username} has been rejected and removed!")
    return redirect('display_all_supports')

def delete_support(request, support_id):
    support = get_object_or_404(Support, id=support_id)
    login_user = support.support_id  
    
    if login_user.is_active:  
        support.delete()
        login_user.delete()
        messages.success(request, f"User {support.username} has been deleted successfully!")
    else:
        messages.error(request, "You cannot delete a user who is not yet approved!")
    
    return redirect('display_all_supports')


@login_required 
def seller_dashboard(request):
    seller = Seller.objects.get(seller_id=request.user)

    total_products = Product.objects.filter(seller=seller).count()
    total_orders = Order.objects.filter(product__seller=seller).count()
    total_revenue = Order.objects.filter(product__seller=seller, payment_verified=True).aggregate(total_revenue=models.Sum('total_amount'))['total_revenue'] or 0

    context = {
        'seller': seller,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_revenue': total_revenue
    }
    return render(request, 'seller/seller_dashboard.html', context)


@login_required
def add_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        category = request.POST.get('category')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        seller = Seller.objects.get(seller_id=request.user)  

        Product.objects.create(
            seller=seller,
            name=name,
            price=price,
            stock=stock,
            category=category,
            description=description,
            image=image
        )
        messages.success(request,'Product is added')
        return redirect('seller_dashboard') 

    return render(request, 'seller/add_product.html')


def display_seller_products(request):
    seller = Seller.objects.get(seller_id=request.user)  
    products = Product.objects.filter(seller=seller)
    return render(request, 'seller/display_seller_products.html', {'products': products})

@login_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, seller__seller_id=request.user)
    
    if request.method == 'POST':
        product.name = request.POST['name']
        product.description = request.POST['description']
        product.price = request.POST['price']
        product.stock = request.POST['stock']
        product.category = request.POST['category']
        
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        
        product.save()
        return redirect('display_seller_products')

    return render(request, 'seller/edit_product.html', {'product': product})


@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, seller__seller_id=request.user)
    product.delete()
    return redirect('display_seller_products')


@login_required
def customer_dashboard(request):
    customer = Customer.objects.get(customer_id=request.user)
    products = Product.objects.all()

    for product in products:
        avg_rating = Review.objects.filter(order__product=product).aggregate(Avg('rating'))['rating__avg']
        product.avg_rating = round(avg_rating) if avg_rating else 0

    return render(request, 'customer/customer_dashboard.html', {'customer': customer, 'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'customer/product_detail.html', {'product': product})



def add_to_cart(request, product_id):
    if request.user.is_authenticated:
        product = get_object_or_404(Product, id=product_id)

        
        try:
            customer = Customer.objects.get(customer_id=request.user)  
        except Customer.DoesNotExist:
            return redirect('login') 
        
        cart_item, created = Cart.objects.get_or_create(customer=customer, product=product)

        if not created:
            cart_item.quantity += 1 
            cart_item.save()

        return redirect('customer_dashboard')  
    else:
        return redirect('login')  




def cart_view(request):
    if request.user.is_authenticated:
        try:
            customer = Customer.objects.get(customer_id=request.user)
        except Customer.DoesNotExist:
            return redirect('login')  

        cart_items = Cart.objects.filter(customer=customer)
        total_price = sum(item.subtotal() for item in cart_items)

        return render(request, 'customer/cart.html', {'cart_items': cart_items, 'total_price': total_price})
    else:
        return redirect('login') 




def increase_quantity(request, item_id):
    cart_item = get_object_or_404(Cart, id=item_id)
       
    if cart_item.product.stock > cart_item.quantity:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_view')


def decrease_quantity(request, item_id):
    cart_item = get_object_or_404(Cart, id=item_id)
       
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()  
    return redirect('cart_view')


def remove_from_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id)
    cart_item.delete()
    return redirect('cart_view')



def checkout(request):
    user = request.user  
    customer = get_object_or_404(Customer, customer_id=user)  

    cart_items = Cart.objects.filter(customer=customer) 
    total_price = sum(item.subtotal() for item in cart_items)  

    return render(request, 'customer/checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price,
        'customer': customer  
    })



@login_required
def place_order(request):
    user = request.user  
    customer = get_object_or_404(Customer, customer_id=user)  

    cart_items = Cart.objects.filter(customer=customer)
    if not cart_items.exists():
        return redirect('cart')

    total_price = sum(item.subtotal() for item in cart_items)

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        
        for item in cart_items:
     
            if item.product.stock >= item.quantity:
                
                Order.objects.create(
                    user=customer,
                    product=item.product,
                    quantity=item.quantity,
                    name=customer.name,
                    address=customer.address,
                    mobile=customer.phone,
                    email=customer.email,
                    payment_method=payment_method,
                   
                    total_amount=item.subtotal(),
                    status="Pending"
                )
                
                item.product.stock -= item.quantity
                item.product.save()
            else:
                return redirect('cart')  

        cart_items.delete() 
        return redirect('order_success')  
    
    return redirect('checkout')



def order_success(request):
    return render(request, 'customer/order_success.html')


@login_required
def customer_orders(request):
    user = request.user  
    customer = Customer.objects.filter(customer_id=user).first()  

    if customer:
        orders = Order.objects.filter(user=customer).order_by('-order_date')  
    else:
        orders = []

    return render(request, 'customer/customer_orders.html', {'orders': orders})


def display_all_products(request):
    products = Product.objects.all()
    return render(request, 'admin/display_all_products.html', {'products': products})

def display_all_orders(request):
    orders = Order.objects.all()
    return render(request, 'admin/display_all_orders.html', {'orders': orders})


def display_seller_orders(request):
    if not request.user.is_authenticated:
        return redirect('login')  

    try:
        seller = Seller.objects.get(seller_id=request.user)  
    except Seller.DoesNotExist:
        return render(request, 'seller/display_seller_orders.html', {'orders': []})  

    seller_products = Product.objects.filter(seller=seller)  
    orders = Order.objects.filter(product__in=seller_products).select_related('user', 'product')  

    delivery_agents = Delivery_agent.objects.filter(seller=seller)

    return render(request, 'seller/display_seller_orders.html', {
        'orders': orders,
        'delivery_agents': delivery_agents
    })



def assign_delivery_agent(request, order_id):
    if request.method == "POST":
        order = get_object_or_404(Order, id=order_id)
        deliveryboy_id = request.POST.get("deliveryboy")  
        if deliveryboy_id:
            deliveryboy = get_object_or_404(Delivery_agent, id=deliveryboy_id)
            order.deliveryboy = deliveryboy
            order.status = "Assigned to Delivery Agent"
            order.save()

    return redirect('display_seller_orders')




@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    customer = get_object_or_404(Customer, customer_id=request.user)

    if not Wishlist.objects.filter(customer=customer, product=product).exists():
        Wishlist.objects.create(customer=customer, product=product)
    return redirect('wishlist')


@login_required
def wishlist(request):
    customer = get_object_or_404(Customer, customer_id=request.user)
    wishlist_items = Wishlist.objects.filter(customer=customer)   
    return render(request, 'customer/wishlist.html', {'wishlist_items': wishlist_items})



@login_required
def remove_from_wishlist(request, product_id):
    customer = get_object_or_404(Customer, customer_id=request.user)
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.filter(customer=customer, product=product).delete()
    return redirect('wishlist')


@login_required
def delivery_dashboard(request):
    delivery_agent = Delivery_agent.objects.get(delivery_id=request.user)
    total_orders = Order.objects.filter(deliveryboy=delivery_agent).count()
    completed_orders = Order.objects.filter(deliveryboy=delivery_agent, status__in=['Delivered', 'Reviewed & Delivered']).count()
    total_revenue = Order.objects.filter(deliveryboy=delivery_agent, status__in=['Delivered', 'Reviewed & Delivered']).aggregate(total_amount=Sum('total_amount'))['total_amount'] or 0

    orders = Order.objects.filter(deliveryboy=delivery_agent)

    context = {
        'total_orders': total_orders,
        'completed_orders': completed_orders,
        'total_revenue': total_revenue,
        'orders': orders,
    }
    
    return render(request, 'delivery/delivery_dashboard.html', context)


@login_required
def delivery_boys_orders(request):
    if request.user.usertype == "Delivery Agent":
        delivery_agent = Delivery_agent.objects.get(delivery_id=request.user)
        orders = Order.objects.filter(deliveryboy=delivery_agent)
    else:
        orders = None

    return render(request, 'delivery/delivery_boys_order.html', {'orders': orders})

def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        
        if new_status in ['Pending', 'Out for Delivery', 'Delivered']:
            order.status = new_status
            order.save()

            payment_verified = request.POST.get('payment_verified')
            if payment_verified == 'on':  
                order.payment_verified = True
                order.save()

            messages.success(request, f"Order ID {order.id} status updated to {new_status}.")
        else:
            messages.error(request, "Invalid status update.")

    return redirect('delivery_boys_orders')


   

@login_required
def add_review(request, order_id):
    order = Order.objects.get(id=order_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        review_text = request.POST.get('review_text')
  
        review = Review(
            order=order,
            customer=order.user,
            rating=rating,
            review_text=review_text
        )
        review.save()
        
        order.status = 'Reviewed & Delivered'
        order.save()

        return redirect('customer_orders') 

    return render(request, 'customer/add_review.html', {'order': order})



def shop(request):
    products = Product.objects.all()
    categories = Product.objects.values('category').distinct()  
    category = request.GET.get('category', '')  
    price_range = request.GET.get('price_range', '') 

    
    if category:
        products = products.filter(category=category)


    if price_range == "low_to_high":
        products = products.order_by('price')  
    elif price_range == "high_to_low":
        products = products.order_by('-price')  
    return render(request, 'customer/shop.html', {
        'products': products,
        'categories': categories,
        'category': category,
        'price_range': price_range,
    })


def product_search(request):
    query = request.GET.get('query', '')
    category = request.GET.get('category', '')
    price_range = request.GET.get('price_range', '')

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query) | products.filter(category__icontains=query)


    if category:
        products = products.filter(category=category)

  
    if price_range == 'low_to_high':
        products = products.order_by('price')
    elif price_range == 'high_to_low':
        products = products.order_by('-price')

    return render(request, 'customer/search_results.html', {
        'products': products,
        'query': query,
        'category': category,
        'price_range': price_range,
    })




@login_required
def seller_reviews(request):
    try:
        seller = Seller.objects.get(seller_id=request.user)  
        products = Product.objects.filter(seller=seller)
        reviews = Review.objects.filter(order__product__in=products)
    except Seller.DoesNotExist:
        reviews = []  
    return render(request, 'seller/seller_reviews.html', {'reviews': reviews})


def delete_review(request, review_id):
    if request.method == 'POST':
        review = get_object_or_404(Review, id=review_id)
        review.delete()
        return redirect('seller_reviews')  

def all_orders_customers(request):
    orders = Order.objects.all()
    
    context = {
        'orders': orders,
    }
    return render(request, 'support/all_orders_customers.html', context)



# def all_reviews_customers(request):  
#     supports = Support.objects.filter(customer__isnull=False)
#     reviews_data = []
#     for support in supports:
       
#         reviews = Review.objects.filter(customer=support.customer)
#         reviews_data.append({
#             'support': support,
#             'reviews': reviews
#         })
#     return render(request, 'support/all_reviews_customers.html', {'reviews_data': reviews_data})


def all_reviews_customers(request):  
    supports = Support.objects.filter(customer__isnull=False)
    reviews_data = []
    for support in supports:
       
        reviews = Review.objects.all()
        reviews_data.append({
            'support': support,
            'reviews': reviews
        })
    return render(request, 'support/all_reviews_customers.html', {'reviews_data': reviews_data})




def add_reply(request, review_id):
    if request.method == "POST":
        reply_text = request.POST.get("reply")
        review = get_object_or_404(Review, id=review_id)
        review.support_reply = reply_text
        review.save()
        return redirect('all_reviews_customers')



def reply_to_review(request, review_id):
    if request.method == "POST":
        review = get_object_or_404(Review, id=review_id)
        seller = get_object_or_404(Seller, seller_id=request.user)  
        reply_text = request.POST.get('reply_text')

        if reply_text:
            Reply.objects.create(review=review, seller=seller, reply_text=reply_text)
            return redirect('seller_reviews') 

    return HttpResponse("Invalid request", status=400)




def customer_reviews(request):
    customer = get_object_or_404(Customer, customer_id=request.user)  
    reviews = Review.objects.filter(customer=customer).prefetch_related('reply_set')

    return render(request, 'customer/customer_reviews.html', {'reviews': reviews})


def chat(request):
    uid = request.session.get("user_id")  # Get logged-in user ID from session
    name = ""
    sellerData = Seller.objects.all()  # Get all sellers
    
    id = request.GET.get("id")  # Get seller ID from request
    
    # Fetch chat messages between customer and seller
    getChatData = Chat.objects.filter(
        Q(customer_id__customer_id=uid) & Q(seller_id=id)
    )

    # Get current time
    current_time = dt.now().strftime("%H:%M")

    # Get customer object
    customer = get_object_or_404(Customer, customer_id=uid)

    if id:
        seller = get_object_or_404(Seller, id=id)
        name = seller.name  # Get seller name

    if request.method == "POST":
        message = request.POST.get("message")
        
        # Save chat message
        Chat.objects.create(
            customer_id=customer,
            seller_id=seller,
            message=message,
            time=current_time,
            utype="Customer"
        )

    return render(request, "customer/chat.html", {
        "sellerData": sellerData,
        "getChatData": getChatData,
        "userid": name,
        "id": id
    })


from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from datetime import datetime as dt
from .models import Chat, Customer, Seller

def reply(request):
    uid = request.session.get("user_id")  # Get logged-in seller ID from session
    name = ""
    customerData = Customer.objects.all()  # Get all customers
    
    id = request.GET.get("id")  # Get customer ID from request
    
    # Fetch chat messages between seller and customer
    getChatData = Chat.objects.filter(
        Q(seller_id__seller_id=uid) & Q(customer_id=id)
    )

    # Get current time
    current_time = dt.now().strftime("%H:%M")

    # Get seller object
    seller = get_object_or_404(Seller, seller_id=uid)

    if id:
        customer = get_object_or_404(Customer, id=id)
        name = customer.name  # Get customer name

    if request.method == "POST":
        message = request.POST.get("message")
        
        # Save chat reply
        Chat.objects.create(
            customer_id=customer,
            seller_id=seller,
            message=message,
            time=current_time,
            utype="Seller"
        )

    return render(request, "seller/reply.html", {
        "customerData": customerData,
        "getChatData": getChatData,
        "userid": name,
        "id": id
    })
