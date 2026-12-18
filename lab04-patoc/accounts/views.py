from orders.pages import page


def profile(request):
    return page("Account", '<h1>My Account</h1><div class="card"><div class="icon">\U0001F44B</div>'
                '<h2 id="hello">Hello, guest!</h2>'
                '<input id="name" placeholder="Type your name"> '
                "<button onclick=\"const n=document.getElementById('name').value.trim();"
                "document.getElementById('hello').textContent='Hello, '+(n||'guest')+'!'\">Greet me</button></div>")
