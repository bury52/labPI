from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from .models import RocketLaunch
from django.urls import reverse
import json
from django.views.decorators.http import require_POST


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


def launches_api(request):
    launches = RocketLaunch.objects.all().order_by('-launch_date', '-id')

    successful_param = request.GET.get('successful')
    if successful_param == 'true':
        launches = launches.filter(is_successful=True)
    elif successful_param == 'false':
        launches = launches.filter(is_successful=False)

    data = []
    for launch in launches:
        data.append({
            "id": launch.id,
            "rocket_name": launch.rocket_name,
            "location": launch.location,
            "launch_date": str(launch.launch_date),
            "is_successful": launch.is_successful,
            "detail_url": reverse('launch_detail', args=[launch.pk]),
        })

    return JsonResponse({"items": data})


@require_POST
def add_launch_api(request):
    try:
        body = json.loads(request.body)
        launch = RocketLaunch.objects.create(
            rocket_name=body.get("rocket_name", "Bez nazwy"),
            location=body.get("location", "Nieznane"),
            launch_date=body.get("launch_date", "2026-12-01"),
            description=body.get("description", ""),
            is_successful=bool(body.get("is_successful", True)),
        )
        return JsonResponse({"status": "ok", "id": launch.id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
