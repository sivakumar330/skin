# ===============================
# CLASSES (EXACT DATASET MATCH)
# ===============================
CLASSES = [
    "Eczema",
    "Melanoma",
    "Atopic Dermatitis",
    "Basal Cell Carcinoma (BCC)",
    "Melanocytic Nevi (NV)",
    "Benign Keratosis-like Lesions (BKL)",
    "Psoriasis",
    "Seborrheic Keratoses",
    "Tinea Ringworm Candidiasis",
    "Warts Molluscum Viral Infections",
    "actinic keratosis",
    "dermatofibroma",
    "nevus",
    "pigmented benign keratosis",
    "squamous cell carcinoma",
    "vascular lesion"
]


# ===============================
# MEDICINE DATABASE (FULL DATA)
# ===============================
MEDICINE_DB = {

    "Eczema": {
        "medicine": ["Moisturizers", "Hydrocortisone Cream"],
        "doctor": "Dermatologist",
        "precautions": ["Avoid harsh soaps", "Moisturize daily"]
    },

    "Atopic Dermatitis": {
        "medicine": ["Topical Steroids", "Antihistamines"],
        "doctor": "Dermatologist",
        "precautions": ["Avoid allergens", "Keep skin hydrated"]
    },

    "Psoriasis": {
        "medicine": ["Vitamin D Cream", "Coal Tar"],
        "doctor": "Dermatologist",
        "precautions": ["Reduce stress", "Avoid smoking"]
    },

    "Tinea Ringworm Candidiasis": {
        "medicine": ["Clotrimazole", "Ketoconazole"],
        "doctor": "Dermatologist",
        "precautions": ["Keep skin dry", "Do not share towels"]
    },

    "Warts Molluscum Viral Infections": {
        "medicine": ["Salicylic Acid", "Cryotherapy"],
        "doctor": "Dermatologist",
        "precautions": ["Avoid scratching", "Prevent skin contact"]
    },

    "Melanoma": {
        "medicine": ["Surgical Removal", "Immunotherapy"],
        "doctor": "Dermatologist / Oncologist",
        "precautions": ["Avoid sunlight", "Monitor moles"]
    },

    "melanoma": {
        "medicine": ["Surgical Excision", "Targeted Therapy"],
        "doctor": "Dermatologist / Oncologist",
        "precautions": ["Immediate medical attention", "Sun protection"]
    },

    "Basal Cell Carcinoma (BCC)": {
        "medicine": ["Surgery", "Radiation Therapy"],
        "doctor": "Dermatologist",
        "precautions": ["Avoid UV exposure", "Early treatment"]
    },

    "basal cell carcinoma": {
        "medicine": ["Mohs Surgery", "Topical Imiquimod"],
        "doctor": "Dermatologist",
        "precautions": ["Sun protection", "Regular checkups"]
    },

    "squamous cell carcinoma": {
        "medicine": ["Surgical Excision", "Radiation"],
        "doctor": "Dermatologist / Oncologist",
        "precautions": ["Do not delay treatment", "Avoid sun"]
    },

    "actinic keratosis": {
        "medicine": ["Cryotherapy", "5-Fluorouracil"],
        "doctor": "Dermatologist",
        "precautions": ["Use sunscreen", "Monitor lesions"]
    },

    "Seborrheic Keratoses": {
        "medicine": ["Cryotherapy", "Laser Removal"],
        "doctor": "Dermatologist",
        "precautions": ["Benign condition"]
    },

    "seborrheic keratosis": {
        "medicine": ["Observation", "Laser Therapy"],
        "doctor": "Dermatologist",
        "precautions": ["No cancer risk"]
    },

    "Benign Keratosis-like Lesions (BKL)": {
        "medicine": ["Observation"],
        "doctor": "Dermatologist",
        "precautions": ["Benign lesion"]
    },

    "pigmented benign keratosis": {
        "medicine": ["Observation"],
        "doctor": "Dermatologist",
        "precautions": ["No treatment needed"]
    },

    "Melanocytic Nevi (NV)": {
        "medicine": ["No medication required"],
        "doctor": "Dermatologist (if changes seen)",
        "precautions": ["Monitor mole changes"]
    },

    "nevus": {
        "medicine": ["No treatment required"],
        "doctor": "Dermatologist",
        "precautions": ["Watch for color/size changes"]
    },

    "dermatofibroma": {
        "medicine": ["No treatment required"],
        "doctor": "Dermatologist",
        "precautions": ["Benign lesion"]
    },

    "vascular lesion": {
        "medicine": ["Laser Therapy"],
        "doctor": "Dermatologist",
        "precautions": ["Usually benign"]
    }
}
