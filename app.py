from flask import Flask, render_template, request, jsonify
import base64

app = Flask(__name__)

# Sezar algoritmi
def caesar_cipher(text, mode='encrypt'):
    shift = 3 if mode == 'encrypt' else -3
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

# Vigenere algoritmi (Kalit: tatu)
def vigenere_cipher(text, mode='encrypt'):
    key = "tatu"
    result = []
    key_idx = 0
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_idx % len(key)].lower()) - ord('a')
            if mode == 'decrypt': shift = -shift
            result.append(chr((ord(char) - start + shift) % 26 + start))
            key_idx += 1
        else:
            result.append(char)
    return "".join(result)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    mode = data.get('mode')
    method = data.get('method')
    text = data.get('text', '')

    if method == "caesar":
        res = caesar_cipher(text, mode)
    elif method == "vigenere":
        res = vigenere_cipher(text, mode)
    elif method == "base64":
        try:
            if mode == 'encrypt':
                res = base64.b64encode(text.encode()).decode()
            else:
                res = base64.b64decode(text.encode()).decode()
        except:
            res = "Xato: Format noto'g'ri!"
    else:
        res = text

    return jsonify({'result': res})

if __name__ == '__main__':
    app.run(debug=True)