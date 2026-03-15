from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import ContactMessageForm
from .models import ContactMessage
from .tasks import send_contact_notification
class ContactCreateView(CreateView):
    model = ContactMessage
    form_class = ContactMessageForm
    template_name = 'contact/contact_page.html'
    success_url = reverse_lazy('contact:index')
    def form_valid(self, form):
        response = super().form_valid(form)
        data = form.cleaned_data
        send_contact_notification.delay(f"Portfolio Contact: {data['subject']}", f"From: {data['full_name']} <{data['email']}>\n\n{data['message']}")
        messages.success(self.request, 'Thanks for your message.')
        return response
