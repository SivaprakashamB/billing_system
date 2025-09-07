from django.core.management.base import BaseCommand
from billing.models import Products

class Command(BaseCommand):
    help = "Seed database with sample products"

    def handle(self, *args, **kwargs):
        products = [
            {"name": "Apple", "product_id": "P001", "available_stock": 100, "price": 120.0, "tax_percentage": 5.0},
            {"name": "Banana", "product_id": "P002", "available_stock": 200, "price": 40.0, "tax_percentage": 2.0},
            {"name": "Milk Packet", "product_id": "P003", "available_stock": 50, "price": 25.0, "tax_percentage": 0.0},
            {"name": "Shampoo", "product_id": "P004", "available_stock": 75, "price": 95.0, "tax_percentage": 12.0},
            {"name": "Rice Bag 10kg", "product_id": "P005", "available_stock": 30, "price": 550.0, "tax_percentage": 5.0},
        ]

        for prod in products:
            obj, created = Products.objects.get_or_create(
                product_id=prod["product_id"],
                defaults=prod
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Added {obj.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"{obj.name} already exists"))
