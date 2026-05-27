from flask import render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Paciente
from . import bp_pacientes


@bp_pacientes.route('/')
def listar():
    pacientes = Paciente.query.all()
    return render_template('pacientes/listar.html', pacientes=pacientes)


@bp_pacientes.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nombre = request.form['nombre'].strip()
        telefono = request.form['telefono'].strip()
        if not nombre or not telefono:
            flash('Todos los campos son obligatorios.', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': 'Todos los campos son obligatorios.'}), 400
            return redirect(url_for('bp_pacientes.crear'))
        paciente = Paciente(nombre=nombre, telefono=telefono)
        db.session.add(paciente)
        db.session.commit()
        flash('Paciente registrado exitosamente.', 'success')
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'success': True, 'id': paciente.id}), 201
        return redirect(url_for('bp_pacientes.listar'))
    return render_template('pacientes/formulario.html', paciente=None, accion='Registrar')


@bp_pacientes.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    paciente = Paciente.query.get_or_404(id)
    if request.method == 'POST':
        paciente.nombre = request.form['nombre'].strip()
        paciente.telefono = request.form['telefono'].strip()
        if not paciente.nombre or not paciente.telefono:
            flash('Todos los campos son obligatorios.', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': 'Todos los campos son obligatorios.'}), 400
            return redirect(url_for('bp_pacientes.editar', id=id))
        db.session.commit()
        flash('Paciente actualizado exitosamente.', 'success')
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'success': True, 'id': paciente.id}), 200
        return redirect(url_for('bp_pacientes.listar'))
    return render_template('pacientes/formulario.html', paciente=paciente, accion='Actualizar')


@bp_pacientes.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    paciente = Paciente.query.get_or_404(id)
    db.session.delete(paciente)
    db.session.commit()
    flash('Paciente eliminado exitosamente.', 'warning')
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True}), 200
    return redirect(url_for('bp_pacientes.listar'))
