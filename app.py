from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import itertools, string

app = Flask(__name__)
CORS(app)

def crack(target):
    common = ["password", "admin", "test", "abc", "user", "root", "guest", "demo", "qwerty", "letmein", "login", "welcome"]
    attempts = 0
    
    for pwd in common:
        attempts += 1
        if pwd == target: return {"success": True, "password": pwd, "attempts": attempts}
    
    chars = string.ascii_lowercase + string.ascii_uppercase
    for length in range(1, 5):
        for combo in itertools.product(chars, repeat=length):
            attempts += 1
            if ''.join(combo) == target: return {"success": True, "password": target, "attempts": attempts}
    
    return {"success": False, "attempts": attempts}

@app.route('/')
def index(): return send_from_directory('.', 'index.html')

@app.route('/bruteforce', methods=['POST'])
def bruteforce():
    data = request.get_json()
    username, password = data.get('username'), data.get('password')
    
    if not username or not password: return jsonify({'success': False, 'error': 'Missing data'}), 400
    if len(password) > 5: return jsonify({'success': False, 'error': 'Too long (max 5 chars)'}), 400
    
    result = crack(password)
    if result['success']: 
        return jsonify({'success': True, 'username': username, 'cracked_password': result['password'], 'attempts': result['attempts']})
    return jsonify({'success': False, 'error': f'Failed after {result["attempts"]} attempts'})

if __name__ == '__main__': 
    import webbrowser
    import threading
    import time
    
    def open_browser():
        time.sleep(1.5)
        webbrowser.open('http://localhost:3000')
    
    threading.Thread(target=open_browser).start()
    app.run(debug=True, port=3000)