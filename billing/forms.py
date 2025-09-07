from django import forms
from django.forms import formset_factory

class BillingForm(forms.Form):
    customer_email = forms.EmailField(label="Customer Email")

    product_id = forms.CharField(label="Product ID")
    quantity = forms.IntegerField(label="Quantity", min_value=1)

    cash_paid = forms.FloatField(label="Cash Paid")

    # Denominations
    note_500 = forms.IntegerField(label="500s", required=False, min_value=0, initial=0)
    note_50 = forms.IntegerField(label="50s", required=False, min_value=0, initial=0)
    note_20 = forms.IntegerField(label="20s", required=False, min_value=0, initial=0)
    note_10 = forms.IntegerField(label="10s", required=False, min_value=0, initial=0)
    note_5 = forms.IntegerField(label="5s", required=False, min_value=0, initial=0)
    note_2 = forms.IntegerField(label="2s", required=False, min_value=0, initial=0)
    note_1 = forms.IntegerField(label="1s", required=False, min_value=0, initial=0)


class CustomerForm(forms.Form):
    customer_email = forms.EmailField(label="Customer Email")

    # Denominations
    note_500 = forms.IntegerField(label="500s", required=False, min_value=0, initial=0)
    note_50 = forms.IntegerField(label="50s", required=False, min_value=0, initial=0)
    note_20 = forms.IntegerField(label="20s", required=False, min_value=0, initial=0)
    note_10 = forms.IntegerField(label="10s", required=False, min_value=0, initial=0)
    note_5 = forms.IntegerField(label="5s", required=False, min_value=0, initial=0)
    note_2 = forms.IntegerField(label="2s", required=False, min_value=0, initial=0)
    note_1 = forms.IntegerField(label="1s", required=False, min_value=0, initial=0)

    cash_paid = forms.FloatField(label="Cash Paid by Customer")


class ProductForm(forms.Form):
    product_id = forms.CharField(label="Product ID")
    quantity = forms.IntegerField(label="Quantity", min_value=1)

ProductFormSet = formset_factory(ProductForm, extra=1)
