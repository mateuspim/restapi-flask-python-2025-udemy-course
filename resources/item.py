import uuid
from flask import request
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from db import items

blp = Blueprint("Items", "items", description="Operations on items")


@blp.route("/item/<string:item_id>")
class item(MethodView):
    def get(self, item_id):
        pass

    def delete(self, item_id):
        pass


@blp.route("/item")
def ItemList(MethodView):
    def post():
        pass

    def put():
        pass
