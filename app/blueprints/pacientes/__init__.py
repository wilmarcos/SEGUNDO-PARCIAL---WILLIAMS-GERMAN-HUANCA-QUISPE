from flask import Blueprint

bp_pacientes = Blueprint('bp_pacientes', __name__, template_folder='../../templates')

from . import routes
