from django import forms

from word.models import Word


class UploadWordForm(forms.ModelForm):

    class Meta:
        model = Word
        fields = ["filename", "file"]
