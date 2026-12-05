from django.shortcuts import render
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect
from django.utils import timezone

def inicio_view(request):
    from secretaria.models import AvisoTransporte
    aviso = AvisoTransporte.objects.filter(data__gte=timezone.localdate()).order_by("data").first()
    return render(request, "core/inicio.html", {"titulo":"GoBus", "aviso":aviso})

def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, "Você saiu da sua conta.")
    return redirect("core:inicio")
