from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "application": "Jenkins GitHub CI/CD Demo",
        "message": "Welcome to Python Flask Application",
        "version": "1.0",
        "status": "Running"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/version')
def version():
    return jsonify({"version": "1.0"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
