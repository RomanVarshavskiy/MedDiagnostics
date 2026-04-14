from django.shortcuts import render


def history(request):
    return render(request, "about/history.html")


def mission(request):
    return render(request, "about/mission.html")


def team(request):
    return render(request, "about/team.html")
