from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def secretaria_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("secretaria:painel")
    erro = ""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active and user.is_staff:
            login(request, user)
            return redirect("secretaria:painel")
        erro = "Usuário ou senha inválidos, ou conta sem acesso à secretaria."
    return render(request, "secretaria/login.html", {"erro": erro, "titulo": "Acesso da secretaria"})
