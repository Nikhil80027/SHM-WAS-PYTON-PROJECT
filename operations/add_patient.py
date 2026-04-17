from models.patient import Patient
from storage.json_store import load_data, save_data
from utils.helpers import generate_patient_id, get_timestamp


def add_patient():
    data = load_data()

    pid = generate_patient_id(data)
    created_time = get_timestamp()

    print("\n--- Add Patient ---")
    name = input("Name: ")
    age = input("Age: ")
    gender = input("Gender: ")
    blood_group = input("Blood Group: ")
    height = input("Height: ")
    weight = input("Weight: ")
    contact = input("Contact: ")
    emergency = input("Emergency Contact: ")

    conditions = input("Conditions : ").split(",")
    allergies = input("Allergies : ").split(",")
    last_checkup = input("Last Checkup Date: ")

    patient = Patient(pid, created_time, name, age, gender, blood_group,
                      height, weight, contact, emergency,
                      conditions, allergies, last_checkup)

    record = {
        "record_time": get_timestamp(),
        "problem": input("Problem: "),
        "doctor": input("Doctor: "),
        "medicines": input("Medicines: "),
        "notes": input("Notes: ")
    }

    patient.add_medical_record(record)

    data.append(patient.to_dict())
    save_data(data)

    print("\nPatient added successfully!")
    print(" Patient ID:", pid)
    print("Name:", name)