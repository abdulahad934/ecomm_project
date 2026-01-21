from django.shortcuts import render, redirect
from .models import Product
from django.contrib.auth import authenticate, login, logout
from django.conf import messages
from django.contrib.auth.models import User


def home(request):
    return render(request, 'home.html')