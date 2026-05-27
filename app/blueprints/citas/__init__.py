from flask import Blueprint

bp_citas = Blueprint('bp_citas', __name__, template_folder='../../templates')

from . import routes
