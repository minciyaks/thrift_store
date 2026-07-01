"""
URL configuration for thrift_store_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from thrift_store_app import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name='index'),
    path('view_login',views.view_login,name='view_login'),
    path('user_logout',views.user_logout,name='user_logout'),

    path("admin_dashboard",views.admin_dashboard,name='admin_dashboard'),
    path('seller_dashboard',views.seller_dashboard,name='seller_dashboard'),
    path('customer_dashboard',views.customer_dashboard,name='customer_dashboard'),
    path('delivery_dashboard',views.delivery_dashboard,name='delivery_dashboard'),
    path('support_dashboard',views.support_dashboard,name='support_dashboard'),


    path('customer_register',views.customer_register,name='customer_register'),
    path('seller_register',views.seller_register,name='seller_register'),
    path('delivery_register',views.delivery_register,name='delivery_register'),
    path("support_register",views.support_register,name='support_register'),

    path('display_all_customers',views.display_all_customers,name='display_all_customers'),
    path('display_all_sellers',views.display_all_sellers,name='display_all_sellers'),
    path('display_all_delivery_agents',views.display_all_delivery_agents,name='display_all_delivery_agents'),
    path('display_all_supports',views.display_all_supports,name='display_all_supports'),

    path("assign_seller/<int:delivery_agent_id>/", views.assign_seller, name="assign_seller"),
     path("assigned_agents/", views.display_assigned_delivery_agents, name="display_assigned_delivery_agents"),

    path('approve_customer/<int:customer_id>/', views.approve_customer, name='approve_customer'),
    path('reject_customer/<int:customer_id>/', views.reject_customer, name='reject_customer'),
    path('delete_customer/<int:customer_id>/', views.delete_customer, name='delete_customer'),


    path('approve_delivery/<int:delivery_id>/', views.approve_delivery, name='approve_delivery'),
    path('reject_delivery/<int:delivery_id>/', views.reject_delivery, name='reject_delivery'),
    path('delete_delivery/<int:delivery_id>/', views.delete_delivery, name='delete_delivery'),

    path('approve_seller/<int:seller_id>/', views.approve_seller, name='approve_seller'),
    path('reject_seller/<int:seller_id>/', views.reject_seller, name='reject_seller'),
    path('delete_seller/<int:seller_id>/', views.delete_seller, name='delete_seller'),

    path('approve_support/<int:support_id>/', views.approve_support, name='approve_support'),
    path('reject_support/<int:support_id>/', views.reject_support, name='reject_support'),
    path('delete_support/<int:support_id>/', views.delete_support, name='delete_support'),

    path('add_product',views.add_product,name='add_product'),
    path('my_products/', views.display_seller_products, name='display_seller_products'),
    path('seller/product/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('seller/product/delete/<int:product_id>/', views.delete_product, name='delete_product'),

    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart_view/', views.cart_view, name='cart_view'),

    path('checkout/', views.checkout, name='checkout'),

    path('place_order/', views.place_order, name='place_order'),
    path('order_success/', views.order_success, name='order_success'),


    path('display_assigned_delivery_agents',views.display_assigned_delivery_agents,name='display_assigned_delivery_agents'),
    
    path('remove_from_cart/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),

    path('cart/increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),

    path('my_orders/', views.customer_orders, name='customer_orders'),

    path('display_all_products',views.display_all_products,name='display_all_products'),
    path('display_all_orders',views.display_all_orders,name='display_all_orders'),
    path('display_seller_orders', views.display_seller_orders, name='display_seller_orders'),
    path('assign_delivery_agent/<int:order_id>/', views.assign_delivery_agent, name='assign_delivery_agent'),
    # path('delivery_orders/', views.delivery_agent_orders, name='delivery_agent_orders'),


    path('wishlist/', views.wishlist, name='wishlist'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),

     path('delivery_boys_orders/', views.delivery_boys_orders, name='delivery_boys_orders'),
     path('update_order_status/<int:order_id>/', views.update_order_status, name='update_order_status'),

    #  path('assigned_orders/', views.assigned_orders, name='assigned_orders'),

    path('add-review/<int:order_id>/', views.add_review, name='add_review'),
    path('shop',views.shop,name='shop'),
    path('search/', views.product_search, name='product_search'),  # URL for search results
    path('product/<int:id>/', views.product_detail, name='product_detail'),

    path('seller/reviews/', views.seller_reviews, name='seller_reviews'),
    path('delete_review/<int:review_id>/', views.delete_review, name='delete_review'),

    path('assign_customer_to_support/<int:support_id>/', views.assign_customer_to_support, name='assign_customer_to_support'),

    path('all_orders_customers', views.all_orders_customers, name='all_orders_customers'),

    path('all_reviews_customers',views.all_reviews_customers,name='all_reviews_customers'),
    path('add_reply/<int:review_id>/', views.add_reply, name='add_reply'),

    path('reply_to_review/<int:review_id>/', views.reply_to_review, name='reply_to_review'),

    path('customer_reviews/', views.customer_reviews, name='customer_reviews'),
    path('chat/', views.chat, name='chat'),
    path('reply/', views.reply, name='reply'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)