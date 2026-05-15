from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class SensorRecord(db.Model):
    __tablename__ = 'sensor_records'

    id = db.Column(db.Integer, primary_key=True)
    sensor_id = db.Column(db.String(50), nullable=False)
    speed = db.Column(db.Float, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    distance = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='valid')
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'sensor_id': self.sensor_id,
            'speed': self.speed,
            'temperature': self.temperature,
            'distance': self.distance,
            'status': self.status,
            'timestamp': str(self.timestamp)
        }