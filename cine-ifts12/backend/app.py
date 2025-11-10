import sys
from pathlib import Path
from flask import Flask, jsonify
from flask_cors import CORS
import os
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.database import db, Pelicula, Usuario
from backend.routes.peliculas import peliculas_bp
from backend.routes.reservas import reservas_bp
from backend.routes.auth import auth_bp

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{basedir}/cine.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

app.register_blueprint(peliculas_bp)
app.register_blueprint(reservas_bp)
app.register_blueprint(auth_bp)

def crear_datos_iniciales():
    if Pelicula.query.first() is None:
        peliculas = [
            Pelicula(
                titulo="Jujutsu Kaisen: Execución",
                año=2025,
                reestreno=False,
                rating=8.5,
                imagen="assets/images/película1.jpg",
                genero="acción",
                duracion="192 min",
                sinopsis="La continuación épica de Jujutsu Kaisen. Yuji Itadori y sus compañeros enfrentan la más grande amenaza jamás vista.",
                en_cartelera=True,
                horarios="10:00,12:30,15:00,17:30,20:00,22:00"
            ),
            Pelicula(
                titulo="Jujutsu Kaisen 0",
                año=2023,
                reestreno=True,
                rating=7.8,
                imagen="assets/images/película2.jpg",
                genero="acción",
                duracion="110 min",
                sinopsis="El origen de la historia. Conoce los antecedentes de Yuji Itadori.",
                en_cartelera=True,
                horarios="11:00,13:30,16:00,18:30,21:00"
            ),
            Pelicula(
                titulo="Chainsaw Man - La película",
                año=2025,
                reestreno=False,
                rating=8.2,
                imagen="assets/images/película3.jpg",
                genero="acción",
                duracion="128 min",
                sinopsis="Acción pura y sin límites. Denji continúa su batalla contra los demonios.",
                en_cartelera=True,
                horarios="10:00,12:30,15:00,17:30,20:00,22:00"
            ),
            Pelicula(
                titulo="Blue Exorcist",
                año=2024,
                reestreno=False,
                rating=8.0,
                imagen="assets/images/película4.jpg",
                genero="acción",
                duracion="145 min",
                sinopsis="Batalla de demonios y humanos. Rin Okumura continúa su viaje.",
                en_cartelera=True,
                horarios="10:00,14:00,17:00,20:00,22:30"
            ),
            Pelicula(
                titulo="Demon Slayer: Castillo Infinito",
                año=2024,
                reestreno=False,
                rating=7.5,
                imagen="assets/images/película5.jpg",
                genero="acción",
                duracion="135 min",
                sinopsis="Batalla épica contra los demonios en el castillo infinito.",
                en_cartelera=True,
                horarios="10:30,13:00,15:30,18:00,20:30,22:45"
            ),
            Pelicula(
                titulo="My Hero Academia: Más Allá",
                año=2024,
                reestreno=False,
                rating=8.3,
                imagen="assets/images/película6.jpg",
                genero="acción",
                duracion="100 min",
                sinopsis="Los héroes enfrentan su mayor desafío en la película más épica.",
                en_cartelera=True,
                horarios="11:00,13:30,16:00,18:30,21:00,23:00"
            )
        ]
        for p in peliculas:
            db.session.add(p)
        db.session.commit()
        print("✅ Películas creadas")

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/', methods=['GET'])
def home():
    return jsonify({"mensaje": "API Cine IFTS12"}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        crear_datos_iniciales()
    
    port = int(os.environ.get('PORT', 5000))
    print(f"\n🎬 Servidor en puerto {port}\n")
    app.run(debug=False, host='0.0.0.0', port=port)