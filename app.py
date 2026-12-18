from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head><title>DanilaGSI Demo</title></head>
<body style="font-family: sans-serif; text-align: center; margin-top: 100px;">
    <h1 id="text">Привет</h1>
    <button onclick="updateText()" style="padding: 10px 20px; font-size: 16px;">Нажми сюда</button>

    <script>
        function updateText() {
            const now = new Date().toLocaleString('ru-RU');
            document.getElementById('text').innerText = 'Привет изменениям в ' + now;
        }
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
