from flask import Blueprint

bp = Blueprint("hello", __name__)

@bp.route("/", methods=["GET"])
def hello():
    return {"message": "Hello, World!"}, 200
