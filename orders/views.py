from django.http import HttpResponse, Http404
from django.middleware.csrf import get_token
from django.utils.html import escape

STYLE = """
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: Arial, sans-serif; background: #f4f7fb; color: #1f2937; min-height: 100vh; display: flex; flex-direction: column; }
  nav { background: #0f2d4a; padding: 14px 32px; display: flex; gap: 24px; align-items: center; }
  nav .brand { color: #fff; font-weight: bold; font-size: 20px; margin-right: auto; text-decoration: none; }
  nav a { color: #cfe3f5; text-decoration: none; font-size: 15px; }
  nav a:hover { color: #fff; }
  .hero { background: linear-gradient(135deg, #0f2d4a, #1b7f9e); color: #fff; padding: 72px 32px; text-align: center; }
  .hero h1 { font-size: 44px; margin-bottom: 12px; }
  .hero p { font-size: 18px; max-width: 640px; margin: 0 auto; line-height: 1.5; }
  .container { max-width: 900px; margin: 0 auto; padding: 40px 24px; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; }
  .card { background: #fff; border-radius: 10px; padding: 22px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
  .card h3 { color: #0f2d4a; margin-bottom: 8px; }
  .card p { line-height: 1.5; font-size: 15px; }
  h2 { color: #0f2d4a; margin-bottom: 14px; }
  p.lead { line-height: 1.7; font-size: 17px; margin-bottom: 16px; }

  /* footer */
  footer { background: #0f2d4a; color: #cfe3f5; margin-top: auto; }
  .footer-bottom {
    border-top: 1px solid rgba(255,255,255,0.15); text-align: center;
    font-size: 13px; color: #8fb3d1; padding: 16px;
  }

  /* contact form */
  .form-card { max-width: 520px; margin: 0 auto; }
  .form-card label { display: block; font-size: 14px; font-weight: bold; color: #0f2d4a; margin: 16px 0 6px; }
  .form-card input, .form-card textarea {
    width: 100%; padding: 11px 12px; border: 1px solid #d1d5db; border-radius: 6px;
    font-size: 15px; font-family: inherit; background: #fff; outline: none;
  }
  .form-card input:focus, .form-card textarea:focus { border-color: #1b7f9e; }
  .form-card textarea { resize: vertical; min-height: 120px; }
  .form-card ::placeholder { color: #9ca3af; }
  .form-card button {
    margin-top: 22px; width: 100%; padding: 12px; background: #0f2d4a; color: #fff;
    border: none; border-radius: 6px; font-size: 16px; cursor: pointer;
  }
  .form-card button:hover { background: #1b7f9e; }
  .alert { padding: 10px 12px; border-radius: 6px; font-size: 14px; margin-bottom: 4px; }
  .alert.error { background: #fee2e2; color: #b91c1c; }
  .alert.success { background: #dcfce7; color: #166534; }

  /* group members */
  .members { max-width: 520px; margin: 0 auto 24px; }
  .members h3 { margin-bottom: 12px; }
  .member { padding: 8px 0; border-bottom: 1px solid #e5e7eb; font-size: 15px; }
  .member:last-child { border-bottom: none; }
  .member span { display: block; color: #6b7280; font-size: 13px; }
</style>
"""

NAV = """
<nav>
  <a class="brand" href="/">GeoReport</a>
  <a href="/">Home</a>
  <a href="/about/">About</a>
  <a href="/contact/">Contact</a>
</nav>
"""

FOOTER = """
<footer>
  <div class="footer-bottom">&copy; 2026 GeoReport. All rights reserved.</div>
</footer>
"""

# Group members and emails
MEMBERS = [
    ("Alqueza, Jesserie", "mjalqueza@tip.edu.ph"),
    ("Faisal, Joharry", "mjfaisal@tip.edu.ph"),
    ("Magayones, Ma. Bea Francine", "mmbfmagayones@tip.edu.ph"),
    ("Magbanua, Melben Carl", "mmcmagbanua@tip.edu.ph"),
    ("Patoc, Marc Adoniss", "mmapatoc@tip.edu.ph"),
    
]


def page(title, body):
    html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        "<title>" + title + "</title>" + STYLE + "</head><body>"
        + NAV + body + FOOTER + "</body></html>"
    )
    return HttpResponse(html)


def home(request):
    body = """
    <div class="hero">
      <h1>GeoReport</h1>
      <p>A location-based community issue reporting and monitoring system.
      Residents report problems like potholes, flooding, and broken streetlights
      by pinning the location on a map, and officials track them until resolved.</p>
    </div>
    <div class="container">
      <div class="cards">
        <div class="card"><h3>Pin the location</h3>
          <p>Use your GPS or drop a marker on the map to show exactly where the problem is.</p></div>
        <div class="card"><h3>Track your report</h3>
          <p>Follow the status from submitted to resolved and get updates along the way.</p></div>
        <div class="card"><h3>Find hotspots</h3>
          <p>Officials can see areas with repeated problems and act on them faster.</p></div>
      </div>
    </div>
    """
    return page("GeoReport - Home", body)


def about(request):
    body = """
    <div class="hero">
      <h1>About GeoReport</h1>
      <p>Connecting residents and barangay officials in one platform.</p>
    </div>
    <div class="container">
      <h2>What is GeoReport?</h2>
      <p class="lead">GeoReport connects residents and barangay officials in one platform.
      Reports use GPS or manual map selection so officials know exactly where the problem is.</p>
      <div class="cards">
        <div class="card"><h3>For residents</h3>
          <p>Report issues online, upload a photo, and monitor progress without visiting an office.</p></div>
        <div class="card"><h3>For officials</h3>
          <p>Review, verify, and assign reports, then analyze where problems keep happening.</p></div>
      </div>
    </div>
    """
    return page("About GeoReport", body)


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")


def contact(request):
    error = ""
    success = ""
    name = email = message = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if not name or not email or not message:
            error = "Please fill out all fields."
        elif "@" not in email or "." not in email:
            error = "Please enter a valid email."
        else:
            print(f"New message from {name} ({email}): {message}")
            success = "Thank you! Your message has been sent."
            name = email = message = ""

    alert = ""
    if error:
        alert = f"<div class='alert error'>{error}</div>"
    elif success:
        alert = f"<div class='alert success'>{success}</div>"

    members_html = "".join(
        f"<div class='member'>{escape(n)}<span>{escape(e)}</span></div>" for n, e in MEMBERS
    )

    body = (
        "<div class='hero'>"
        "<h1>Contact GeoReport</h1>"
        "<p>Send us your questions or feedback and our team will get back to you.</p>"
        "</div>"
        "<div class='container'>"
        "<div class='card members'>"
        "<h3>Group 3 Members</h3>"
        + members_html +
        "</div>"
        "<div class='card form-card'>"
        + alert +
        "<form method='POST'>"
        f"<input type='hidden' name='csrfmiddlewaretoken' value='{get_token(request)}'>"
        "<label>Name</label>"
        f"<input type='text' name='name' placeholder='e.g. Juan Dela Cruz' value='{escape(name)}'>"
        "<label>Email</label>"
        f"<input type='email' name='email' placeholder='e.g. juan@email.com' value='{escape(email)}'>"
        "<label>Message</label>"
        f"<textarea name='message' placeholder='Write your concern or question here...'>{escape(message)}</textarea>"
        "<button type='submit'>Send Message</button>"
        "</form>"
        "</div>"
        "</div>"
    )
    return page("Contact GeoReport", body)