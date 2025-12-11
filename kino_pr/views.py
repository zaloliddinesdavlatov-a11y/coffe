from django.shortcuts import render, get_object_or_404
from .models import Kino

def home(request):
    kinolar = Kino.objects.all()
    return render(request, 'home.html', {'kinolar': kinolar})


def kino_detail(request, pk):
    kino = get_object_or_404(Kino, pk=pk)
    return render(request, 'detail.html', {'kino': kino})
