from flask import Blueprint

bp_medicos = Blueprint('bp_medicos', __name__, template_folder='../../templates')

from . import routes
