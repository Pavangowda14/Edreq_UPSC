from django.shortcuts import render

def optional(request):
    return render(request,"optional_subjects/optional.html")
