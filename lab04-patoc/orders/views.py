from django.http import Http404
from django.utils.html import escape

from .pages import page

MENU = {1: ("Milk Tea", 90, "\U0001F9CB"), 2: ("Burger", 75, "\U0001F354"),
        3: ("Fries", 50, "\U0001F35F"), 4: ("Pizza", 150, "\U0001F355")}


def home(request):
    cards = "".join(
        f'<div class="card" style="animation-delay:{i * 0.1}s"><div class="icon">{icon}</div><h3>{name}</h3>'
        f'<div class="price">PHP {price}</div><br>'
        f'<span class="qty"><button onclick="change({item_id},-1)">-</button> <span id="q{item_id}">0</span> '
        f'<button onclick="change({item_id},1)">+</button></span><br>'
        f'<a class="btn ghost" href="/items/{item_id}/">View</a></div>'
        for i, (item_id, (name, price, icon)) in enumerate(MENU.items())
    )
    prices = {item_id: price for item_id, (name, price, icon) in MENU.items()}
    icons = {item_id: icon for item_id, (name, price, icon) in MENU.items()}
    script = """<script>
      const prices = PRICES; const icons = ICONS; const qty = {};
      function refresh() {
        let total = 0, count = 0;
        for (const key in qty) { total += qty[key] * prices[key]; count += qty[key]; }
        const t = document.getElementById("total"); t.textContent = total;
        t.classList.remove("pop"); void t.offsetWidth; t.classList.add("pop");
        document.getElementById("count").textContent = count;
      }
      function change(id, step) {
        const next = (qty[id] || 0) + step;
        if (next < 0) return;
        if (next > 10) { toast("Maximum of 10 per item"); return; }
        qty[id] = next;
        document.getElementById("q" + id).textContent = next;
        if (step > 0) toast("Added " + icons[id]);
        refresh();
      }
      function checkout() {
        const total = Number(document.getElementById("total").textContent);
        if (total === 0) { toast("Your cart is empty"); return; }
        burst("\\u{1F389}"); burst("\\u{1F355}"); toast("Order placed! Total PHP " + total);
      }
      function clearCart() {
        for (const key in qty) { qty[key] = 0; document.getElementById("q" + key).textContent = 0; }
        refresh();
      }
    </script>""".replace("PRICES", str(prices)).replace("ICONS", str(icons))
    hero = ('<div class="hero"><span class="float" style="left:4%;top:20px">\U0001F354</span>'
            '<span class="float" style="right:5%;top:10px;animation-delay:1s">\U0001F35F</span>'
            '<span class="float" style="left:14%;top:120px;animation-delay:2s">\U0001F9CB</span>'
            '<span class="float" style="right:15%;top:110px;animation-delay:.5s">\U0001F355</span>'
            "<h1>Food Ordering System</h1><p>Order your favorite food online.</p></div>")
    bar = ('<div class="cartbar"><span>\U0001F6D2 Items: <b id="count">0</b></span>'
           '<span>Total: PHP <b id="total">0</b></span>'
           '<button onclick="checkout()">Place order</button>'
           '<button class="ghost" onclick="clearCart()" style="background:transparent;border:2px solid #fff">Clear</button></div>')
    return page("Home", hero + f'<div class="grid">{cards}</div>' + bar + script)


def about(request):
    return page("About", '<h1>About</h1><div class="card"><div class="icon">\U0001F6F5</div>'
                "<p>Food Ordering System lets customers order meals quickly.</p>"
                '<a class="btn" href="/">Start ordering</a></div>')


def get_item(item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return MENU.get(item_id, ("Not on the menu yet", 0, "\U0001F37D"))


def detail(request, item_id):
    name, price, icon = get_item(item_id)
    previous = f'<a class="btn" href="/items/{item_id - 1}/">Previous</a>' if item_id > 1 else ""
    actions = "".join(f'<a class="btn" href="/items/{item_id}/{a}/">{a.title()}</a>'
                      for a in ("order", "favorite", "cancel"))
    return page(f"Item {item_id}",
                f'<div class="card"><div class="icon">{icon}</div><h1>Item number {item_id}</h1>'
                f'<h2>{name}</h2><div class="price">PHP {price}</div><br>{actions}</div><br>'
                f'{previous}<a class="btn" href="/items/{item_id + 1}/">Next</a><br><br>'
                '<input id="go" type="number" min="1" placeholder="Item ID"> '
                "<button onclick=\"const v=document.getElementById('go').value;"
                "if(v) location.href='/items/'+v+'/'\">Go</button>")


def item_action(request, item_id, action):
    name, price, icon = get_item(item_id)
    return page("Action",
                f'<div class="card"><div class="icon">{icon}</div><h1>{name}</h1>'
                f"<h2>Item ID: {item_id}</h2><h2>Action: {escape(action)}</h2>"
                f'<a class="btn" href="/items/{item_id}/">Back to item</a> <a class="btn ghost" href="/">Menu</a></div>')


MEMBERS = [
    ("Marc Adoniss B. Patoc", "mmapatoc@tip.edu.ph"),
    ("Member 2 name", "member2 email"),
    ("Member 3 name", "member3 email"),
]


def contact(request):
    cards = "".join(
        f'<div class="card"><div class="icon">\U0001F464</div><h3>{escape(name)}</h3><p>{escape(email)}</p>'
        f'<button data-email="{escape(email)}" onclick="copyEmail(this)">Copy email</button></div>'
        for name, email in MEMBERS
    )
    script = """<script>
      function copyEmail(button) {
        navigator.clipboard.writeText(button.dataset.email);
        button.textContent = "Copied!";
        setTimeout(() => button.textContent = "Copy email", 1500);
      }
    </script>"""
    return page("Contact", f'<h1>Contact Us</h1><p>Meet our group.</p><div class="grid">{cards}</div>' + script)
