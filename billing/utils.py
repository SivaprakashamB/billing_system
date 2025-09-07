from django.core.mail import EmailMessage
from django.template.loader import render_to_string
import threading


def calculate_denominations(balance):
    notes = [500, 50, 20, 10, 5, 2, 1]
    result = {}
    remaining = int(balance)

    for n in notes:
        result[n], remaining = divmod(remaining, n)

    return result


def send_invoice_email_async(to_email, context):
    subject = "Your Invoice from Billing System"
    body = render_to_string("invoice_email.html", context)

    email = EmailMessage(subject, body, to=[to_email])
    email.content_subtype = "html"

    # Run in background thread
    threading.Thread(target=email.send, daemon=True).start()
