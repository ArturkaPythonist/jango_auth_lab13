from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.middleware.csrf import get_token
from django.shortcuts import redirect
from django.utils.html import escape

BASE_STYLE = """
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: #f4f6f8; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; }
  .card { background: #fff; padding: 28px 32px; border-radius: 12px; box-shadow: 0 4px 18px rgba(0,0,0,0.08); width: 320px; }
  h1 { margin-top: 0; font-size: 22px; color: #1f2937; }
  input { width: 100%; padding: 10px 12px; margin-bottom: 12px; border: 1px solid #d1d5db; border-radius: 8px; box-sizing: border-box; font-size: 14px; }
  button, a.btn { display: inline-block; width: 100%; text-align: center; padding: 10px 12px; background: #2563eb; color: #fff; border: none; border-radius: 8px; font-size: 14px; text-decoration: none; cursor: pointer; box-sizing: border-box; }
  button:hover, a.btn:hover { background: #1d4ed8; }
  .error { color: #dc2626; font-size: 14px; margin-bottom: 12px; }
</style>
"""


def home_view(request):
    return redirect("profile")


def login_view(request):
    error_html = ""
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("profile")
        error_html = '<p class="error">Неверный логин или пароль</p>'

    html = f"""<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>Вход</title>{BASE_STYLE}</head>
<body>
  <div class="card">
    <h1>Вход в систему</h1>
    {error_html}
    <form method="post">
      <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
      <input type="text" name="username" placeholder="Логин" required>
      <input type="password" name="password" placeholder="Пароль" required>
      <button type="submit">Войти</button>
    </form>
  </div>
</body>
</html>"""
    return HttpResponse(html)


@login_required(login_url="/login/")
def profile_view(request):
    name = escape(request.user.username)
    html = f"""<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>Профиль</title>{BASE_STYLE}</head>
<body>
  <div class="card">
    <h1>Привет, {name}!</h1>
    <p>Вы успешно вошли в систему.</p>
    <a class="btn" href="/logout/">Выйти</a>
  </div>
</body>
</html>"""
    return HttpResponse(html)


def logout_view(request):
    logout(request)
    return redirect("login")
