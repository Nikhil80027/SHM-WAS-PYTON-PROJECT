
class Patient:
    def __init__(self, pid, created_at, name, age, gender, blood_group,
                 height, weight, contact, emergency_contact,
                 conditions, allergies, last_checkup):

        self.patient_id = pid
        self.created_at = created_at
        self.name = name
        self.age = age
        self.gender = gender
        self.blood_group = blood_group
        self.height = height
        self.weight = weight
        self.contact = contact
        self.emergency_contact = emergency_contact
        self.conditions = conditions
        self.allergies = allergies
        self.last_checkup = last_checkup

        # 🔥 NEW ADDITIONS
        self.medical_history = []
        self.vitals = []
        self.symptoms = []
        self.tests = []
        self.prescriptions = []
        self.appointments = []
    def add_medical_record(self, record):
        self.medical_history.append(record)

    def to_dict(self):
        return self.__dict__