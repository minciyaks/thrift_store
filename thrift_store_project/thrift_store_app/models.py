from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import Avg

# Create your models here.
class Login(AbstractUser):
    usertype=models.CharField(max_length=50)
    viewpassword=models.CharField(max_length=50)

class Customer(models.Model):
    customer_id = models.ForeignKey(Login,on_delete=models.CASCADE)
    username = models.CharField(max_length=20,null=True)
    name = models.CharField(max_length=20,null=True)
    email = models.EmailField(max_length=30,null=True)
    address = models.TextField(max_length=50,null=True)
    phone = models.IntegerField(null=True)
    image = models.ImageField(upload_to='Image',null=True)


class Seller(models.Model):
    seller_id = models.ForeignKey(Login,on_delete=models.CASCADE)
    username = models.CharField(max_length=20,null=True)
    name = models.CharField(max_length=20,null=True)
    email = models.EmailField(max_length=30,null=True)
    address = models.TextField(max_length=50,null=True)
    phone = models.IntegerField(null=True)
    image = models.ImageField(upload_to='Image',null=True)

class Delivery_agent(models.Model):
    delivery_id = models.ForeignKey(Login, on_delete=models.CASCADE,related_name='delivery_agents')
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, null=True, blank=True)  
    username = models.CharField(max_length=20, null=True)
    name = models.CharField(max_length=20, null=True)
    email = models.EmailField(max_length=30, null=True)
    address = models.TextField(max_length=50, null=True)
    phone = models.IntegerField(null=True)
    image = models.ImageField(upload_to='Image', null=True)


class Support(models.Model):
    support_id = models.ForeignKey(Login,on_delete=models.CASCADE)
    username = models.CharField(max_length=20,null=True)
    name = models.CharField(max_length=20,null=True)
    email = models.EmailField(max_length=30,null=True)
    address = models.TextField(max_length=50,null=True)
    phone = models.IntegerField(null=True)
    image = models.ImageField(upload_to='Image',null=True)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)


class Product(models.Model):
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE) 
    name = models.CharField(max_length=100, null=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    stock = models.PositiveIntegerField(default=0)  
    category = models.CharField(max_length=50, null=True)  
    image = models.ImageField(upload_to='Images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True) 


class Wishlist(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('customer', 'product')

class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)  
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  
    quantity = models.PositiveIntegerField(default=1)  
    added_at = models.DateTimeField(auto_now_add=True)

    def subtotal(self):
        return self.quantity * self.product.price 


class Order(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.CASCADE,null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True)  
    quantity = models.IntegerField(default=1,null=True)
    name = models.CharField(max_length=100,null=True)
    address = models.CharField(max_length=255,null=True)
    mobile = models.CharField(max_length=20,null=True)
    email = models.EmailField(null=True)
    payment_method = models.CharField(max_length=50)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2,null=True)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=40, default='Pending',null=True) 
    deliveryboy = models.ForeignKey(Delivery_agent, null=True, blank=True, on_delete=models.SET_NULL)

    payment_verified = models.BooleanField(default=False)


    # client_status = models.CharField(max_length=40, default='Pending',null=True)


class Review(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(choices=[(1, '1 Star'), (2, '2 Stars'), (3, '3 Stars'), (4, '4 Stars'), (5, '5 Stars')])
    review_text = models.TextField(max_length=500, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    support_reply = models.TextField(max_length=500, null=True, blank=True)  # Add this field

    def avg_rating(self):
        reviews = Review.objects.filter(order__product=self)
        if reviews:
            return reviews.aggregate(Avg('rating'))['rating__avg']
        return 0  
    
class Reply(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    reply_text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)


class Chat(models.Model):
    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)
    seller_id = models.ForeignKey(Seller, on_delete=models.CASCADE)
    message = models.CharField(max_length=300)
    date = models.DateField(auto_now=True)
    time = models.CharField(max_length=100)
    utype = models.CharField(max_length=100)