import os
import json
from flask import Flask, request, jsonify
import ccxt  # Borsa bağlantısı için

app = Flask(__name__)

@app.route('/', methods=['GET'])
def health_check():
    return "Webhook receiver is alive", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    # Güvenlik kontrolü: TradingView'den gelen isteğin doğruluğunu teyit et
    auth_header = request.headers.get('Authorization')
    expected_secret = os.environ.get('WEBHOOK_SECRET')
    if not auth_header or auth_header != f"Bearer {expected_secret}":
        return jsonify({"error": "Unauthorized"}), 401

    # Gelen JSON verisini al
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid payload"}), 400

    print(f"Alınan sinyal: {data}") # Vercel loglarında görünür

    # --- BURASI ÖNEMLİ ---
    # Gelen sinyale göre borsaya emir gönderme mantığını buraya ekle.
    # Örnek: if data.get('action') == 'buy': borsa.al(...)
    # Şimdilik sadece sinyali loglayıp başarılı dönüyoruz.
    # --- BURASI ÖNEMLİ ---

    return jsonify({"status": "success", "received": data}), 200

# Vercel'in uygulamayı tanıması için 'app' değişkeni yeterlidir.
