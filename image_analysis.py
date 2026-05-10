import random

def analyze_mri(image_path):

    results = [

        {
            "diagnosis": "Normal Brain MRI",
            "confidence": "96%",
            "summary": "No major neurological abnormality detected."
        },

        {
            "diagnosis": "Possible Brain Tumor",
            "confidence": "89%",
            "summary": "Abnormal tissue growth detected in frontal region."
        },

        {
            "diagnosis": "Mild Ischemic Stroke",
            "confidence": "84%",
            "summary": "Small ischemic area observed in cerebral hemisphere."
        },

        {
            "diagnosis": "Early Neurological Inflammation",
            "confidence": "81%",
            "summary": "Mild inflammatory indicators detected."
        }

    ]

    return random.choice(results)