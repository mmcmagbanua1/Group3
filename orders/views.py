from django.http import HttpResponse, Http404


def home(request):
    return HttpResponse(
        "<h1>GeoReport</h1>"
        "<p>A location-based community issue reporting and monitoring system. "
        "Residents report problems like potholes, flooding, and broken streetlights "
        "by pinning the location on a map, and officials track them until resolved.</p>"
    )


def about(request):
    return HttpResponse(
        "<h1>About GeoReport</h1>"
        "<p>GeoReport connects residents and barangay officials in one platform. "
        "Reports use GPS or manual map selection so officials know exactly where "
        "the problem is. Built by Group 3 for CIT 511.</p>"
    )


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")