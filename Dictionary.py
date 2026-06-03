# -----------------------------------------
#            <<    Dictionary     >>
# -----------------------------------------
# [1]  Dict Items Are Enclosed in Curly Braces
# [2]  Dict Items Are Contains Key : Value
# [3]  Dict Key Need To Be Immutable => (Number, String, Tuple) List Not Allowed
# [4]  Dict Value Can Have Any Data Types
# [5]  Dict Key Need To Be Unique
# [6]  Dict Is Not Ordered You Access Its Element With Key
# -----------------------------------------

User = {
     "Name" : "Mohammed",
     "Age"  : 25,
     "Country" : "Egypt",
     "Job" : "Biomedical Specialist",
     "Skills" : ["Data Analysis", "Problem Resolution", "Technical Writing"]
}

print(User)
print(User["Job"])
print(User.get("Job"))

print(User.keys())
print(User.values())

# Two-Dimensional Dictionary

languages ={
    "One" : {
        "Name" : "Python",
        "Progress" : "60%"
    },
    "Two" : {
         "Name" : "C++",
        "Progress" : "40%"
    },
    "Three" : {
         "Name" : "Html",
        "Progress" : "70%"
    },
    "Four" : {
         "Name" : "Css",
        "Progress" : "50%"
        }
    }

print(languages)
print(languages["Two"])
print(languages["Four"]["Progress"])

# Dictionary Length

print(len(languages))
print(len(languages["Three"]))

# Create Dictionary From Variables

Diagnostic_Equipment = {
    "one" : "MRI",
    "two" : "CT Scan",
    "three" : "Ultrasound",
    "four" : "ECG",
    "five" : "EEG",
    "six" : "X-ray"
}

Life_Support_Equipment = {
    "one" : "Ventilators",
    "two" : "Dialysis Machines",
    "three" : "Defibrillators"
}

Therapeutic_Equipment = {
    "one" : "Infusion Pumps",
    "two" : "Surgical laser devices",
    "three" : "Physical therapy devices"
}

Laboratory_Equipment = {
    "one" : "Hematology Analyzers",
    "two" : "Centrifuges",
    "three" : "Microscopes"
}

Surgical_Equipment = {
    "one" : "Anesthesia Machines",
    "two" : "Electrosurgical Units"
}

All_Equipment = {
    "One" : Diagnostic_Equipment,
    "Two" : Life_Support_Equipment,
    "Three" : Therapeutic_Equipment,
    "Four" : Laboratory_Equipment,
    "Five" : Surgical_Equipment
}

print(All_Equipment)

# -----------------------------------------
#      <<    Dictionary Methods    >>
# -----------------------------------------

# clear()

Horus = {
    "Name" : "Mohammed"
}

print(Horus)
Horus.clear()
print(Horus)

print("_" * 50)

# update()

Hospital = {
    "Laboratory" : "Centrifuges"
}

print(Hospital)
Hospital.update({"Diagnostic" : "EEG"})
print(Hospital)

Hospital["Life Support"] = "Ventilators"
print(Hospital)

print("_" * 50)

# copy()

Diagnostic = {
    "Ultrasound_1" : "2D Ultrasound"
}

print(Diagnostic)
Horus= Diagnostic.copy()
print(Horus)
Diagnostic.update({"Ultrasound_2" : "3D Ultrasound"})
print(Diagnostic)
print(Horus)

print("_" * 50)

# setdefault()

Ultrasound = {
    "Doppler_1" : "Color Doppler",
    "Doppler_2" : "Spectral Doppler"
}

print(Ultrasound)
print(Ultrasound.setdefault("Doppler_2", "4D Ultrasound"))
print(Ultrasound)

print("_" * 50)

# popitem()                   # Dictionary بيطبع أخر حاجة متضافة في الـ 

Ultrasound = {
    "Probes_1" : "Abdominal/Transabdominal",
    "Probes_2" : "Endovaginal / Endorectal",
    "Probes_3" : "Echocardiography",
    "Probes_4" : "POCUS"
}

print(Ultrasound)
print(Ultrasound.popitem())

print("_" * 50)

# items()

Laboratory = {
    "Centrifuge_1" : "Microcentrifuge",
    "Centrifuge_2" : "Benchtop Centrifuge",
    "Centrifuge_3" : "Hematocrit Centrifuge",
}

All_Centrifuge = Laboratory.items()
print(Laboratory)
Laboratory["Centrifuge_4"] = "Ultracentrifuges"
print(All_Centrifuge)

print("_" * 50)
 
 # fromkeys()

Rotor_Types = ("Fixed-Angle Rotor", "Swinging-Bucket / Horizontal Rotor")
Result = "Rotor Types"

print(dict.fromkeys(Rotor_Types, Result))
