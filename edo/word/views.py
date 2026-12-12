from pathlib import Path

from django.shortcuts import render
from rest_framework.views import APIView

from word.forms import UploadWordForm


# Create your views here.
class UploadWord(APIView):

    def get(self, request):
        form = UploadWordForm()
        return render(request, 'upload_word.html', {'form':form})

    def post(self, request):
        form = UploadWordForm(request.POST, request.FILES)
        if form.is_valid():
            word = form.save(commit=False)
            print(f"0: {word.filename}")
            if not word.filename:
                print(f"1: {word.filename}")
                word.filename = form.cleaned_data['file'].name
            print(f"2 : {word.filename}")
            word.file.name = word.filename + ".docx"
            print(f"3: {word.file}")
            word.user_id = request.user
            word.length = 1
            word.save()
            word.filename = Path(word.file.name).name
            word.save(update_fields=['filename'])
            return render(request, 'upload_word.html', {'form':UploadWordForm(),
                                                        'status': f"Файл {word.filename} "})
        return render(request, 'upload_word', {'form': form})






