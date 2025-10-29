from django.contrib import admin
from django.urls import path
from .views import markets_view, markets_single_view, sellers_view, product_view, product_single_view, sellers_single_view

urlpatterns = [
    path('market/', markets_view),
    path('market/<int:pk>/', markets_single_view, name="market-detail"),
    path('seller/', sellers_view),
    path('seller/<int:pk>/', sellers_single_view, name="seller-detail"),
    path('product/', product_view),
    path('product/<int:pk>/', product_single_view, name="product-detail")
]
