from django.urls import path
from . import views

urlpatterns = [
    path("billing/", views.billing_page, name="billing_page"),
    path("purchases/<str:email>/", views.customer_purchases, name="customer_purchases"),
    path("purchase/<int:purchase_id>/", views.purchase_detail, name="purchase_detail"),
]
