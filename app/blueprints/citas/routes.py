from flask import render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
from app import db
from app.models import Cita, Medico, Paciente
from . import bp_citas


@bp_citas.route('/')
def listar():
    citas = Cita.query.all()
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/listar.html', citas=citas, medicos=medicos, pacientes=pacientes)


@bp_citas.route('/crear', methods=['GET', 'POST'])
def crear():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    if request.method == 'POST':
        try:
            fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
            hora = datetime.strptime(request.form['hora'], '%H:%M').time()
            medico_id = int(request.form['medico_id'])
            paciente_id = int(request.form['paciente_id'])
            cita = Cita(fecha=fecha, hora=hora, medico_id=medico_id, paciente_id=paciente_id)
            db.session.add(cita)
            db.session.commit()
            flash('Cita registrada exitosamente.', 'success')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'success': True, 'id': cita.id}), 201
            return redirect(url_for('bp_citas.listar'))
        except Exception as e:
            flash(f'Error al registrar la cita: {str(e)}', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': str(e)}), 400
    return render_template('citas/formulario.html', cita=None, medicos=medicos,
                           pacientes=pacientes, accion='Registrar')


@bp_citas.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    if request.method == 'POST':
        try:
            cita.fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
            cita.hora = datetime.strptime(request.form['hora'], '%H:%M').time()
            cita.medico_id = int(request.form['medico_id'])
            cita.paciente_id = int(request.form['paciente_id'])
            db.session.commit()
            flash('Cita actualizada exitosamente.', 'success')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'success': True, 'id': cita.id}), 200
            return redirect(url_for('bp_citas.listar'))
        except Exception as e:
            flash(f'Error al actualizar la cita: {str(e)}', 'danger')
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': str(e)}), 400
    return render_template('citas/formulario.html', cita=cita, medicos=medicos,
                           pacientes=pacientes, accion='Actualizar')


@bp_citas.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    flash('Cita eliminada exitosamente.', 'warning')
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({'success': True}), 200
    return redirect(url_for('bp_citas.listar'))
