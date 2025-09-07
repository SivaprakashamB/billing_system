from django.shortcuts import render
from django.db import transaction
from django.contrib import messages
from .forms import CustomerForm, ProductFormSet
from .models import Customer, Products, Purchase, PurchaseItem
from .utils import calculate_denominations
from .utils import send_invoice_email_async


def billing_page(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        product_ids = request.POST.getlist("product_id[]")
        quantities = request.POST.getlist("quantity[]")

        if form.is_valid():
            email = form.cleaned_data['customer_email']
            cash_paid = form.cleaned_data['cash_paid']

            customer, _ = Customer.objects.get_or_create(email=email)

            total_without_tax, total_tax, net_price = 0, 0, 0
            items_data = []

            for pid, qty in zip(product_ids, quantities):
                if not pid or not qty:
                    continue
                qty = int(qty)
                try:
                    product = Products.objects.get(product_id=pid)
                except Products.DoesNotExist:
                    messages.error(request, f"Invalid Product ID: {pid}")
                    continue

                unit_price = product.price
                purchase_price = unit_price * qty
                tax_amount = purchase_price * (product.tax_percentage / 100)
                total_price = purchase_price + tax_amount

                total_without_tax += purchase_price
                total_tax += tax_amount
                net_price += total_price

                items_data.append({
                    "product": product,
                    "quantity": qty,
                    "unit_price": unit_price,
                    "purchase_price": purchase_price,
                    "tax_percentage": product.tax_percentage,
                    "tax_amount": tax_amount,
                    "total_price": total_price
                })

            balance_returned = cash_paid - net_price
            denominations = calculate_denominations(balance_returned if balance_returned > 0 else 0)

            with transaction.atomic():
                purchase = Purchase.objects.create(
                    customer=customer,
                    total_without_tax=total_without_tax,
                    total_tax=total_tax,
                    net_price=net_price,
                    cash_paid=cash_paid,
                    balance_returned=balance_returned
                )
                for item in items_data:
                    PurchaseItem.objects.create(purchase=purchase, **item)

            # email send
            send_invoice_email_async(
                email,
                {
                    "purchase": purchase,
                    "items": purchase.items.all(),
                }
            )

            return render(request, "invoice.html", {
                "purchase": purchase,
                "items": purchase.items.all(),
                "denominations": denominations
            })
    else:
        form = CustomerForm()

    return render(request, "billing_page.html", {"form": form})


from django.shortcuts import render, get_object_or_404
from .models import Customer, Purchase

def customer_purchases(request, email):
    customer = get_object_or_404(Customer, email=email)
    purchases = Purchase.objects.filter(customer=customer).order_by("-created_at")
    return render(request, "purchase_list.html", {
        "customer": customer,
        "purchases": purchases
    })

def purchase_detail(request, purchase_id):
    purchase = get_object_or_404(Purchase, id=purchase_id)
    return render(request, "invoice.html", {
        "purchase": purchase,
        "items": purchase.items.all(),
        "denominations": {}  # optional: re-calc or store with purchase
    })


