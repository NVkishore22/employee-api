from flask import Flask, jsonify
app = Flask(__name__)
@app.get('/employees')
def employees():
    return jsonify([{'id': 1, 'name': 'Demo Employee'}])
