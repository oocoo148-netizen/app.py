from flask import Flask, request, render_template_string, session, redirect, url_for
import requests
import re
import os

app = Flask(__name__)
app.secret_key = "FAIROS2008_SECRET"

ADMIN_PASSWORD = "112233445511"

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>FAIROS2008</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap" rel="stylesheet">
<style>
body {
    margin:0;
    font-family:Cairo;
    background:#0a0a0f;
    color:#00ff88;
    text-align:center;
}

.card {
    margin-top:50px;
    padding:20px;
}

.logo {
    font-size:40px;
    font-weight:bold;
    color:#00ff88;
    text-shadow:0 0 10px #00ff88;
}

input {
    padding:10px;
    width:80%;
    border-radius:10px;
    border:none;
    margin-top:10px;
}

button {
    padding:10px 20px;
    margin-top:10px;
    border:none;
    border-radius:10px;
    background:#00aa55;
    color:white;
    cursor:pointer;
}

.box {
    margin-top:20px;
    padding:15px;
    border:1px solid #00ff88;
    border-radius:10px;
}

a {
    color:#00ff88;
    text-decoration:none;
}
</style>
</head>
<body>

<div class="card">

<div class="logo">FAIROS2008</div>
<p>Facebook ID Tool</p>

<form method="POST">
<input name="url" placeholder="ضع رابط فيسبوك">
<br>
<button type="submit">استخراج</button>
</form>

{% if result %}
<div class="box">{{result}}</div>
{% endif %}

<hr>

<p>تواصل معي:</p>
<a href="https://t.me/F_O_70">Telegram</a> |
<a href="https://instagram.com/5k._ti">Instagram</a>

<br><br>
<a href="/admin">Admin Panel</a>

</div>

</body>
</html>
"""

ADMIN = """
<h2>Admin Login</h2>
<form method="POST">
<input type="password" name="password">
<button>Login</button>
</form>
"""

DASH = """
<h1>Welcome Admin</h1>
<p>FAIROS2008 Dashboard</p>
<a href="/logout">Logout</a>
"""


def get_id(url):
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent":"Mozilla/5.0"})
        m = re.search(r'"userID"\s*:\s*"(\d+)"', r.text)
        if m:
            return m.group(1)
        return "لم يتم العثور على ID"
    except:
        return "خطأ في الاتصال"


@app.route("/", methods=["GET","POST"])
def home():
    result = None

    if request.method == "POST":
        url = request.form.get("url")
        result = get_id(url)

    return render_template_string(HTML, result=result)


@app.route("/admin", methods=["GET","POST"])
def admin():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect("/dashboard")
        return "Wrong password"

    return ADMIN


@app.route("/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect("/admin")
    return DASH


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)