from django.urls import path

from word import views

app_name = 'word'

urlpatterns = [
    path("upload_word", views.UploadWord.as_view(), name='upload_word'),
]