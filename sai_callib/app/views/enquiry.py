from django.shortcuts import render


def enquiry(request):
    return render(request, "app/enquiry.html")
