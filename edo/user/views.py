from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from rest_framework.renderers import TemplateHTMLRenderer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated

from .forms import CustomCreationForm


def home(request):
    return render(request, 'home.html', {
        'register_form': CustomCreationForm(),
        'login_form': AuthenticationForm(request),
    })


class Register(APIView):
    renderer_classes = [TemplateHTMLRenderer]
    template_name = 'home.html'
    def post(self, request):
        form = CustomCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user:home')
        return Response(
                    {
                        'register_form': form,
                        'login_form': AuthenticationForm(),
                    },
                    template_name='home.html',
                )


class Login(APIView):
    renderer_classes = [TemplateHTMLRenderer]
    template_name = 'home.html'
    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('user:profile')
        return Response(
                    {
                        'register_form': CustomCreationForm(),
                        'login_form': form,
                        'show_login': True,
                    },
                    template_name='home.html',
                    status=400,
                )


class Logout(APIView):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    def post(self, request):
        print(request.user)
        if request.user.is_authenticated:
            logout(request)
        return redirect('user:home')


class Profile(APIView):
    def get(self, request):
        return render(request, 'account.html')

