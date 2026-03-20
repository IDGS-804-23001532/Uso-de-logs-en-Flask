from flask import Blueprint, render_template, current_app
from flask_security import login_required, current_user
from flask_security.decorators import roles_required
import logging
import os
from . import db

main = Blueprint('main', __name__)

# DEFINIMOS LA RUTA PRINCIPAL /
@main.route("/")
def index():
    current_app.logger.debug('Arranque de la aplicacion')
    return render_template('index.html')

# DEFINIMOS LA RUTA DE LA PAGINA /PROFILE
@main.route('/profile')
@login_required # el usuario primero tiene que estar logeado
@roles_required('admin') # el usuario debe ser tipo admin
def profile():
    return render_template('profile.html', name=current_user.name)