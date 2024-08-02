from django.shortcuts import render

def downloads(request):
    return render(request, "downloads/downloads.html")


def static_downloads(request):
    return render(request,"downloads/static_downloads.html")

def dynamic_downloads(request):
    return render(request,"downloads/dynamic_downloads.html")
