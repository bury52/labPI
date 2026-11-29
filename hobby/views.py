
# Create your views here.

from django.shortcuts import render, get_object_or_404
from .models import RocketLaunch


def home(request):
    context = {
        "hobby_name": "Oglądanie startów rakiet",
        "description": "Lubię oglądać starty rakiet. zarówno na żywo, "
                       "jak i transmisje online. Fascynuje mnie moment "
                       "odpalenia silników i wznoszenia się rakiety.",
    }
    return render(request, "hobby/home.html", context)


def about(request):
    context = {
        "about_text": "Startami rakiet interesuję się od kilku lat. "
                      "Śledzę transmisje agencji kosmicznych (NASA, SpaceX, ESA) "
                      "oraz prywatnych firm. Najbardziej lubię nocne starty, "
                      "kiedy widać smugę i blask silników na niebie.",
    }
    return render(request, "hobby/about.html", context)


def gallery(request):
    launches = RocketLaunch.objects.all().order_by('-launch_date')
    context = {
        "launches": launches
    }
    return render(request, "hobby/gallery.html", context)

def launch_detail(request, pk):
    launch = get_object_or_404(RocketLaunch, pk=pk)
    context = {
        "launch": launch
    }
    return render(request, "hobby/detail.html", context)