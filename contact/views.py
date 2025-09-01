from django.shortcuts import render
from django.conf import settings
from django.core.mail import EmailMessage
from .forms import ContactForm
from .models import ContactMessage



def home(request):
    return render(request, 'contact/home.html')

from django.shortcuts import render
from django.conf import settings
from django.core.mail import EmailMessage
from .forms import ContactForm
from .models import ContactMessage

from django.shortcuts import render
from django.conf import settings
from django.core.mail import EmailMessage
from .forms import ContactForm
from .models import ContactMessage


def contact_view(request):
    form = ContactForm(request.POST or None)
    success = False
    if form.is_valid():
        cd = form.cleaned_data

        # Save message to DB
        ContactMessage.objects.create(
            name=cd['your_name'],
            email=cd['your_email'],
            subject=cd['subject'],
            message=cd['message']
        )

        # Send email ONLY to your friend
        recipients = ['sameedahmed1000@gmail.com']

        email = EmailMessage(
            subject=cd['subject'],
            body=f"From: {cd['your_name']} <{cd['your_email']}>\n\n{cd['message']}",
            from_email=settings.EMAIL_HOST_USER,  # Your Gmail app email
            to=recipients,
            headers={'Reply-To': cd['your_email']},  # Replies go to the sender who filled the form
        )
        email.send(fail_silently=False)

        success = True
        form = ContactForm()  # Reset form after sending
    return render(request, 'contact/contact.html', {'form': form, 'success': success})



def message_list(request):
    messages = ContactMessage.objects.all().order_by('-sent_at')  # Newest first
    return render(request, 'contact/message_list.html', {'messages': messages})
