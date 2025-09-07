from django.db import models

class Products(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=50, unique=True)
    available_stock = models.IntegerField()
    price = models.FloatField()
    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.product_id})"

class Customer(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email

class Purchase(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total_without_tax = models.FloatField()
    total_tax = models.FloatField()
    net_price = models.FloatField()
    cash_paid = models.FloatField()
    balance_returned = models.FloatField()

    def __str__(self):
        return f"Purchase {self.id} - {self.customer.email}"

class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    unit_price = models.FloatField()
    purchase_price = models.FloatField()
    tax_percentage = models.FloatField()
    tax_amount = models.FloatField()
    total_price = models.FloatField()
