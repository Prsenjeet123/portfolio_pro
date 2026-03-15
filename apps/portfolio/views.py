from django.conf import settings
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render
from django.views import View

from apps.contact.models import ContactMessage
from apps.portfolio.models import SiteProfile
from apps.portfolio.github_utils import fetch_github_repos


class HomeView(View):
    template_name = "portfolio/home.html"

    def get_context_data(self):
        return {
            "profile": SiteProfile.objects.filter(is_active=True).first(),
            "github_repos": fetch_github_repos(),
        }

    def get(self, request, *args, **kwargs):
        context = self.get_context_data()
        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message_text = request.POST.get("message", "").strip()

        context = self.get_context_data()

        if not name or not email or not message_text:
            messages.error(request, "Please fill in all fields.")
            return render(request, self.template_name, context)

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message_text,
        )

        try:
            send_mail(
                subject=f"Portfolio Contact from {name}",
                message=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message_text}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_RECEIVER_EMAIL],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully.")
        except Exception:
            messages.warning(
                request,
                "Your message was saved, but email delivery is not configured correctly yet."
            )

        return render(request, self.template_name, context)