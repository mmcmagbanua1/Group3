from django.http import HttpResponse, Http404


def home(request):
    return HttpResponse("<h1>ProductName</h1><p>Short description of product.</p>")


def about(request):
    return HttpResponse("<h1>About ProductName</h1><p>Built by Group 3 for CIT 511.</p>")


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")