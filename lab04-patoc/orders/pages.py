from django.http import HttpResponse

STYLE = """
<style>
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body { margin: 0; font-family: Segoe UI, Arial, sans-serif; color: #fff; min-height: 100vh;
         background: linear-gradient(-45deg, #1a0533, #3b0a45, #0b1f4d, #5a1030);
         background-size: 400% 400%; animation: flow 18s ease infinite; padding-bottom: 90px; }
  @keyframes flow { 0% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } 100% { background-position: 0% 50%; } }
  nav { position: sticky; top: 0; z-index: 10; display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
        padding: 12px 24px; background: rgba(20,8,40,.65); backdrop-filter: blur(12px);
        border-bottom: 1px solid rgba(255,255,255,.15); }
  .brand { font-weight: 800; font-size: 1.2rem; margin-right: auto;
           background: linear-gradient(90deg, #ffb347, #ff3d81); -webkit-background-clip: text; color: transparent; }
  nav a.link { color: #fff; text-decoration: none; padding: 7px 15px; border-radius: 20px; font-weight: 600; opacity: .85; }
  nav a.link:hover { background: linear-gradient(90deg, #ff7a18, #ff3d81); opacity: 1; }
  main { max-width: 1000px; margin: 30px auto; padding: 0 20px; text-align: center; }
  .hero { padding: 30px 10px 10px; position: relative; }
  .hero h1 { font-size: clamp(2.2rem, 6vw, 3.6rem); margin: 0 0 8px; letter-spacing: -1px;
             background: linear-gradient(90deg, #ffd34e, #ff3d81, #8a5cff); -webkit-background-clip: text; color: transparent; }
  .hero p { font-size: 1.15rem; opacity: .85; margin-top: 0; }
  .float { position: absolute; font-size: 2.2rem; animation: bob 4s ease-in-out infinite; opacity: .9; }
  @keyframes bob { 50% { transform: translateY(-14px) rotate(8deg); } }
  h1, h2, h3 { margin-top: 0; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 22px; margin: 28px 0; }
  .card { position: relative; background: rgba(255,255,255,.09); backdrop-filter: blur(10px);
          border: 1px solid rgba(255,255,255,.22); border-radius: 22px; padding: 24px;
          box-shadow: 0 10px 35px rgba(0,0,0,.35); transition: transform .25s, box-shadow .25s;
          animation: rise .6s ease both; }
  .card:hover { transform: translateY(-10px) scale(1.03); box-shadow: 0 18px 45px rgba(255,61,129,.45); }
  .icon { font-size: 3.6rem; display: inline-block; transition: transform .3s; }
  .card:hover .icon { transform: rotate(-10deg) scale(1.25); }
  .price { display: inline-block; padding: 4px 14px; border-radius: 20px; font-weight: 700;
           background: linear-gradient(90deg, #ff7a18, #ff3d81); margin: 4px 0 10px; }
  .btn, button { display: inline-block; border: 0; cursor: pointer; margin: 4px; padding: 9px 18px;
          border-radius: 24px; background: linear-gradient(90deg, #ff7a18, #ff3d81); color: #fff;
          font-weight: 700; font-size: .95rem; text-decoration: none; transition: transform .15s, box-shadow .15s; }
  .btn:hover, button:hover { transform: scale(1.1); box-shadow: 0 6px 18px rgba(255,61,129,.6); }
  .btn.ghost { background: transparent; border: 2px solid rgba(255,255,255,.5); }
  .qty { display: inline-flex; align-items: center; gap: 6px; font-size: 1.3rem; font-weight: 800; }
  .qty button { width: 38px; height: 38px; padding: 0; font-size: 1.2rem; }
  input { padding: 10px 16px; border-radius: 24px; border: 2px solid rgba(255,255,255,.4); font-size: 1rem;
          background: rgba(255,255,255,.12); color: #fff; outline: none; }
  input::placeholder { color: rgba(255,255,255,.6); }
  input:focus { border-color: #ff3d81; box-shadow: 0 0 14px rgba(255,61,129,.7); }
  .cartbar { position: fixed; left: 0; right: 0; bottom: 0; z-index: 20; display: flex; justify-content: center;
             align-items: center; gap: 18px; flex-wrap: wrap; padding: 14px;
             background: rgba(20,8,40,.85); backdrop-filter: blur(14px); border-top: 1px solid rgba(255,255,255,.2); }
  .cartbar b { font-size: 1.3rem; color: #ffd34e; }
  .pop { animation: pop .3s; }
  @keyframes pop { 50% { transform: scale(1.4); } }
  .toast { position: fixed; top: 80px; left: 50%; transform: translateX(-50%) translateY(-30px); opacity: 0;
           background: #fff; color: #3b0a45; padding: 12px 24px; border-radius: 30px; font-weight: 700;
           transition: .35s; z-index: 30; }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
  .burst { position: fixed; font-size: 2rem; pointer-events: none; z-index: 40; animation: fly 1.4s ease-out forwards; }
  @keyframes fly { to { transform: translate(var(--x), var(--y)) rotate(360deg); opacity: 0; } }
  @keyframes rise { from { opacity: 0; transform: translateY(30px); } to { opacity: 1; transform: none; } }
  a { color: #ffd34e; }
</style>
"""

NAV = """<nav><span class="brand">\U0001F355 Food Ordering</span>
<a class="link" href="/">Home</a><a class="link" href="/about/">About</a><a class="link" href="/items/1/">Items</a>
<a class="link" href="/contact/">Contact</a><a class="link" href="/accounts/">Account</a></nav>
<div class="toast" id="toast"></div>
<script>
  function toast(text) {
    const t = document.getElementById("toast"); t.textContent = text; t.classList.add("show");
    clearTimeout(window.tt); window.tt = setTimeout(() => t.classList.remove("show"), 1800);
  }
  function burst(emoji) {
    for (let i = 0; i < 18; i++) {
      const e = document.createElement("span"); e.className = "burst"; e.textContent = emoji;
      e.style.left = "50%"; e.style.top = "60%";
      e.style.setProperty("--x", (Math.random() * 700 - 350) + "px");
      e.style.setProperty("--y", (Math.random() * -500 - 50) + "px");
      document.body.appendChild(e); setTimeout(() => e.remove(), 1400);
    }
  }
</script>"""


def page(title, body):
    return HttpResponse(
        f'<!DOCTYPE html><html><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{title}</title>{STYLE}</head><body>{NAV}<main>{body}</main></body></html>"
    )
