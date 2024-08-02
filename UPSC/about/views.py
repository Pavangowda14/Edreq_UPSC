from django.shortcuts import render

def prelims_gs1(request):
    return render(request, "about/prelims_GS1.html")

def prelims_gs2(request):
    return render(request, "about/prelims_GS2.html")

