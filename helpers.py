import json
from datetime import datetime

def generate_test_data():
    """Generate test data for API tests"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return {
        "name": f"user_{timestamp}",
        "job": f"job_{timestamp}",
        "email": f"email_{timestamp}@example.com"
    }

def read_json_file(file_path):
    """Read data from a JSON file"""
    with open(file_path, 'r') as file:
        return json.load(file)

def write_json_file(file_path, data):
    """Write data to a JSON file"""
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)