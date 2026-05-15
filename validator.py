def validate_sensor_data(data):
    errors = []
    # Check required fields exist
    required_fields = ['sensor_id', 'speed', 'temperature', 'distance']
    for field in required_fields:
        if field not in data:
            errors.append(f'Missing required field: {field}')
    # If fields missing, return error immediately
    if errors:
        return False, errors
    # Validate sensor_id
    if not isinstance(data['sensor_id'], str) or len(data['sensor_id']) == 0:
        errors.append(f'sensor_id must be a non-empty string')
    # Validate speed
    if not isinstance(data['speed'], (int, float)):
        errors.append(f'speed must be a number')
    elif data['speed'] < 0 or data['speed'] > 300:
        errors.append(f'speed must be between 0 and 300 km/hr')
    # Validate Temperature
    if not isinstance(data['temperature'], (int, float)):
        errors.append(f'temperature must be a number')
    elif data['temperature'] < -50 or data['temperature'] > 150:
        errors.append(f'temperature must be between -50 and 150 celsius')
    # Validate Distance
    if not isinstance(data['distance'], (int, float)):
        errors.append(f'distance must be a number')
    elif data['distance'] < 0:
        errors.append(f'distance cannot be negative')
    if errors:
        return False, errors
    return True, []

