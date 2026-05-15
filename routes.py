from flask import Blueprint, request, jsonify
from models import db, SensorRecord
from validator import validate_sensor_data
sensor_bp = Blueprint('sensor', __name__)

# ─── Route 1: Health Check ───────────────────────────────
@sensor_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'running',
        'message': 'ADAS data quality UPI is up'
    }), 200

# ─── Route 2: Upload Sensor Data ─────────────────────────
@sensor_bp.route('/sensor/upload', methods=['POST'])
def upload_sensor_data():
    data = request.get_json()
    if not data:
        return jsonify({'error' : 'No data provided'}), 400
    # Validate incoming data
    is_valid, errors = validate_sensor_data(data)
    if not is_valid:
        return jsonify({
            'status' : 'rejected',
            'errors' : errors
        }), 422
    # Save to database
    record = SensorRecord(
        sensor_id = data['sensor_id'],
        speed = data['speed'],
        temperature = data['temperature'],
        distance = data['distance'],
        status = 'valid'
    )
    db.session.add(record)
    db.session.commit()

    return jsonify({
        'status' : 'success',
        'message' : 'Sensor data saved successfully',
        'record' : record.to_dict()
    }), 201

# ─── Route 3: Get All Records ─────────────────────────────
@sensor_bp.route('/sensor/records', methods=['GET'])
def get_records():
    records = SensorRecord.query.all()
    return jsonify({
        'total' : len(records),
        'records' : [r.to_dict() for r in records]
    }), 200

# ─── Route 4: Get Quality Report ──────────────────────────
@sensor_bp.route('/sensor/report', methods=['GET'])
def get_report():
    total = SensorRecord.query.count()
    valid = SensorRecord.query.filter_by(status='valid').count()
    return jsonify({
        'total_records' : total,
        'valid_records' : valid,
        'data_quality_score' : f"{(valid/total*100):.2f}%" if total > 0 else "No data yet"
    }),200

