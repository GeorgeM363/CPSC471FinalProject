from django import forms
from .models import Forum, Message

class ForumForm(forms.ModelForm):
    class Meta:
        model = Forum
        fields = ["permissions"]

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 3, "placeholder": "Message"})}