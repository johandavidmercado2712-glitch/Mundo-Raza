from flask import Blueprint, request, jsonify
from controllers.dog import get_all_breeds, search_breed
from models.dog import DogSearchModel

# Blueprint con prefijo /dogs
router = Blueprint("dogs", __name__, url_prefix="/dogs")


@router.route("/breeds", methods=["GET"])
def get_breeds():
  
    raza = request.args.get("raza")
    
    if raza:
        # Buscar raza específica
        model = DogSearchModel(raza=raza)
        return jsonify(search_breed(model))
    
    # Retornar todas las razas
    return jsonify(get_all_breeds())


@router.route("/search", methods=["POST"])
def search_dog():

    data = request.get_json()
    raza = data.get("raza") if data else None
    
    model = DogSearchModel(raza=raza)
    return jsonify(search_breed(model))