from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_payment_email(booking_ref, amount):
    subject = "Booking Payment Confirmation"
    message = f"Your payment for booking {booking_ref} of amount {amount} ETB was successful."
    send_mail(subject, message, "noreply@alxtravel.com", ["user@example.com"])

@shared_task
def send_booking_confirmation_email(user_email, booking_id):
    subject = "Booking Confirmation"
    message = f"Thank you for your booking! Your booking ID is {booking_id}."
    send_mail(
        subject,
        message,
        None,  # DEFAULT_FROM_EMAIL
        [user_email],
        fail_silently=False,
    )
    return f"Booking confirmation sent to {user_email}"