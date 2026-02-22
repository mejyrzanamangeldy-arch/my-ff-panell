from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

# Настройки твоего софта (70% хедшот)
settings = {
    "aim_active": False,
    "headshot_rate": 70
}

@app.route('/')
def index():
    # Твой личный "Офис" в Safari
    color = "green" if settings["aim_active"] else "red"
    status = "РАБОТАЕТ" if settings["aim_active"] else "ВЫКЛЮЧЕН"
    
    html = f'''
    <body style="background:#111; color:white; text-align:center; font-family:sans-serif; padding-top:100px;">
        <h1>FF CLOUD CONTROL</h1>
        <div style="font-size:24px; color:{color}; margin-bottom:40px;">СТАТУС: {status}</div>
        <a href="/start"><button style="padding:20px 40px; background:green; color:white; border:none; border-radius:10px; font-weight:bold;">START SOFT</button></a>
        <br><br>
        <a href="/stop"><button style="padding:20px 40px; background:red; color:white; border:none; border-radius:10px; font-weight:bold;">STOP & CLEAN</button></a>
        <p style="margin-top:50px; color:gray;">Настройка: 70% Headshot</p>
    </body>
    '''
    return render_template_string(html)

@app.route('/start')
def start():
    settings["aim_active"] = True
    return '<script>window.location.href="/";</script>'

@app.route('/stop')
def stop():
    settings["aim_active"] = False
    return '<script>window.location.href="/";</script>'

@app.route('/get_config')
def get_config():
    return jsonify(settings)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
