from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "mensaje": "Bienvenido a mi API",
        "rutas_disponibles": ["/", "/items", "/items/<id>"]
    })

@app.route('/items')
def get_items():
    items = [
        {"id": 1, "nombre": "Laptop", "precio": 1500},
        {"id": 2, "nombre": "Mouse", "precio": 25},
        {"id": 3, "nombre": "Teclado", "precio": 75}
    ]
    return jsonify(items)

@app.route('/items/<int:item_id>')
def get_item(item_id):
    items = [
        {"id": 1, "nombre": "Laptop", "precio": 1500},
        {"id": 2, "nombre": "Mouse", "precio": 25},
        {"id": 3, "nombre": "Teclado", "precio": 75}
    ]
    
    item = next((item for item in items if item["id"] == item_id), None)
    
    if item:
        return jsonify(item)
    else:
        return jsonify({"error": "Item no encontrado"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
