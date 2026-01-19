from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import (
    HomePageView, AboutPageView,
    CoffeeShopListView, CoffeeShopDetailView,
    CoffeeShopCreateView, CoffeeShopUpdateView,
    CoffeeShopDeleteView
)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    # Cart
path('about/', AboutPageView.as_view(), name='about'),
    path("cart/", views.cart_view, name="cart"),
    path('cart/add/<str:product_name>/', views.cart_add, name='cart_add'),
    path("cart/remove/<slug:item_slug>/", views.cart_remove, name="cart_remove"),
    path("order/<slug:item_slug>/", views.order_page, name="order_page"),
    path('payment/', views.payment_page, name='payment'),
    path("contact/", views.contact, name="contact"),
    path('coffeeshop/', CoffeeShopListView.as_view(), name='coffeeshop_list'),
    path('coffeeshop/<int:pk>/', CoffeeShopDetailView.as_view(), name='coffeeshop_detail'),
    path('coffeeshop/create/', CoffeeShopCreateView.as_view(), name='coffeeshop_create'),
    path('coffeeshop/<int:pk>/edit/', CoffeeShopUpdateView.as_view(), name='coffeeshop_update'),
    path('coffeeshop/<int:pk>/delete/', CoffeeShopDeleteView.as_view(), name='coffeeshop_delete'),
]
