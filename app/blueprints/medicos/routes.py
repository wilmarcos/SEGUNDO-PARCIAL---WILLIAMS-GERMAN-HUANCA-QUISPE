from flask import render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Medico
from . import bp_medicos


@bp_medicos.route('/')
def listar():
    medicos = Medico.query.all()
    return render_template('medicos/listar.html', medicos=medicos)


@bp_medicos.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        especialidad = request.form['especialidad'].strip()
        if not nombre or not especialidad:
            flash('Todos los campos son obligatorios.', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': 'Todos los campos son obligatorios.'}), 400
            return redirect(url_for('bp_medicos.crear'))
        medico = Medico(nombre=nombre, especialidad=especialidad)
        db.session.add(medico)
        db.session.commit()
        flash('Médico registrado exitosamente.', 'success')
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'success': True, 'id': medico.id}), 201
        return redirect(url_for('bp_medicos.listar'))
    return render_template('medicos/formulario.html', medico=None, accion='Registrar')


@bp_medicos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    medico = Medico.query.get_or_404(id)
    if request.method == 'POST':
        medico.nombre = request.form['nombre'].strip()
        medico.especialidad = request.form['especialidad'].strip()
        if not medico.nombre or not medico.especialidad:
            flash('Todos los campos son obligatorios.', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': 'Todos los campos son obligatorios.'}), 400
            return redirect(url_for('bp_medicos.editar', id=id))
        db.session.commit()
        flash('Médico actualizado exitosamente.', 'success')
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'success': True, 'id': medico.id}), 200
        return redirect(url_for('bp_medicos.listar'))
    return render_template('medicos/formulario.html', medico=medico, accion='Actualizar')


@bp_medicos.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    flash('Médico eliminado exitosamente.', 'warning')
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True}), 200
    return redirect(url_for('bp_medicos.listar'))
