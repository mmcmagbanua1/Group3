from django.http import Http404, HttpResponse


def home(request):
    return HttpResponse("<h1>Food Ordering System</h1><p>Order your favorite food online.</p>")


def about(request):
    return HttpResponse("<h1>About</h1><p>Food Ordering System lets customers order meals quickly.</p>")


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"<h1>Item number {item_id}</h1>")