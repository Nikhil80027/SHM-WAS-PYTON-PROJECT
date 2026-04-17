import datetime

def generate_patient_id(data):
    return len(data) + 1

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")