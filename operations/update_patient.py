from storage.json_store import load_data, save_data
from utils.helpers import get_timestamp


def update_patient():
    data = load_data()

    if not data:
        print("No records found!")
        return

    pid = int(input("Enter Patient ID: "))
    patient = next((p for p in data if p["patient_id"] == pid), None)

    if not patient:
        print("Patient not found!")
        return

    # 🔥 FIX: ensure ALL fields exist
    patient.setdefault("medical_history", [])
    patient.setdefault("vitals", [])
    patient.setdefault("symptoms", [])
    patient.setdefault("tests", [])
    patient.setdefault("prescriptions", [])
    patient.setdefault("appointments", [])

    while True:

        print("\n===== UPDATE MENU =====")
        print("1. Update Basic Details")
        print("2. Add Medical Record")
        print("3. Add Vitals")
        print("4. Add Symptoms")
        print("5. Add Test")
        print("6. Add Prescription")
        print("7. Add Doctor Visit")
        print("8. Back")

        ch = input("Enter choice: ")

        # -------- BASIC --------
        if ch == "1":
            patient["contact"] = input("New Contact: ")
            patient["weight"] = input("New Weight: ")
            print("Updated!")

        # -------- MEDICAL --------
        elif ch == "2":
            patient["medical_history"].append({
                "record_time": get_timestamp(),
                "problem": input("Problem: "),
                "doctor": input("Doctor: "),
                "notes": input("Notes: ")
            })
            print("Medical record added!")

        # -------- VITALS --------
        elif ch == "3":
            bp = input("BP: ")
            hr = input("Heart Rate: ")

            patient["vitals"].append({
                "time": get_timestamp(),
                "bp": bp,
                "heart_rate": hr
            })
            print("Vitals added!")

        # -------- SYMPTOMS --------
        elif ch == "4":
            patient["symptoms"].append({
                "time": get_timestamp(),
                "name": input("Symptom: "),
                "severity": input("Severity: ")
            })
            print("Symptom added!")

        # -------- TEST --------
        elif ch == "5":
            patient["tests"].append({
                "time": get_timestamp(),
                "test": input("Test: "),
                "value": input("Value: ")
            })
            print("Test added!")

        # -------- PRESCRIPTION --------
        elif ch == "6":
            patient["prescriptions"].append({
                "time": get_timestamp(),
                "doctor": input("Doctor: "),
                "medicines": input("Medicines: ")
            })
            print("Prescription added!")

        # -------- VISIT --------
        elif ch == "7":
            patient["appointments"].append({
                "time": get_timestamp(),
                "doctor": input("Doctor: "),
                "date": input("Date: "),
                "bill": float(input("Bill: "))
            })
            print("Visit added!")

        elif ch == "8":
            break

        else:
            print("Invalid choice!")

        # 🔥 SAVE AFTER EVERY ACTION
        save_data(data)