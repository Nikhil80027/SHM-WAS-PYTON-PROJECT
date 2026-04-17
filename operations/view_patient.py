from storage.json_store import load_data

def view_patient():
    data = load_data()
    if not data:
        print("No records found!")
        return

    pid = int(input("Enter Patient ID: "))
    patient = next((p for p in data if p["patient_id"] == pid), None)

    if not patient:
        print("Patient not found!")
        return

    # ensure fields
    patient.setdefault("medical_history", [])
    patient.setdefault("vitals", [])
    patient.setdefault("symptoms", [])
    patient.setdefault("tests", [])
    patient.setdefault("prescriptions", [])
    patient.setdefault("appointments", [])

    print("\n========== FULL PATIENT PROFILE ==========")

    print(f"\nID: {patient['patient_id']}")
    print(f"Name: {patient['name']}")
    print(f"Age: {patient['age']}")
    print(f"Gender: {patient['gender']}")
    print(f"Blood Group: {patient['blood_group']}")
    print(f"Height: {patient['height']}")
    print(f"Weight: {patient['weight']}")
    print(f"Contact: {patient['contact']}")

    # -------- MEDICAL HISTORY --------
    print("\n--- MEDICAL HISTORY ---")
    if patient["medical_history"]:
        for r in patient["medical_history"]:
            print(r)
    else:
        print("No records")

    # -------- VITALS --------
    print("\n--- VITALS ---")
    if patient["vitals"]:
        for v in patient["vitals"]:
            print(v)
    else:
        print("No vitals data")

    # -------- SYMPTOMS --------
    print("\n--- SYMPTOMS ---")
    if patient["symptoms"]:
        for s in patient["symptoms"]:
            print(s)
    else:
        print("No symptoms data")

    # -------- TESTS --------
    print("\n--- TESTS ---")
    if patient["tests"]:
        for t in patient["tests"]:
            print(t)
    else:
        print("No test data")

    # -------- PRESCRIPTIONS --------
    print("\n--- PRESCRIPTIONS ---")
    if patient["prescriptions"]:
        for p in patient["prescriptions"]:
            print(p)
    else:
        print("No prescription data")

    # -------- DOCTOR VISITS --------
    print("\n--- DOCTOR VISITS ---")
    if patient["appointments"]:
        for a in patient["appointments"]:
            print(a)
    else:
        print("No visit data")