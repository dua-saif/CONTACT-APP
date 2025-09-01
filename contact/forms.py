from django import forms

class ContactForm(forms.Form):
    your_name = forms.CharField(max_length=100, label='Your Name')
    your_email = forms.EmailField(label='Your Email')
    friend_name = forms.CharField(max_length=100, label="Friend's Name")
    friend_email = forms.EmailField(label="Friend's Email")
    subject = forms.CharField(max_length=150)
    message = forms.CharField(widget=forms.Textarea)

