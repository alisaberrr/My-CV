from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        full_message = f"From: {name} <{email}>\n\n{message}"

        send_mail(
            subject=f"New CV contact from {name}",
            message=full_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=["alysaber2008@gmail.com"],
            fail_silently=False,
        )

        messages.success(request, "Thanks! Your message has been sent.")
        return redirect("cv_page")  # replace with your CV page's URL name

    return render(request, "index.html")