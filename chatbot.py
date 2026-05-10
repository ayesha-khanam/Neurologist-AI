def ask_neuro_ai(question):

    question = question.lower()

    if "headache" in question:

        return """
Neurological Assessment Report

Possible Neurological Conditions:
• Migraine Disorder
• Tension-Type Headache
• Early Neurological Stress Response

Observed Symptoms:
• Persistent headache
• Pressure sensation
• Possible light sensitivity

Medical Recommendation:
• Maintain hydration
• Reduce screen exposure
• Monitor symptom frequency
• Neurological consultation recommended if symptoms continue for more than 48 hours

Severity Level:
Moderate
"""

    elif "stroke" in question:

        return """
Neurological Emergency Assessment

Potential Stroke Indicators:
• Sudden numbness
• Facial asymmetry
• Difficulty speaking
• Sudden vision impairment

Urgency Level:
HIGH

Immediate Actions:
• Seek emergency medical care immediately
• MRI brain scan recommended
• Neurological monitoring required
"""

    elif "memory" in question:

        return """
Cognitive Neurological Assessment

Possible Causes:
• Stress-related cognitive impairment
• Vitamin deficiency
• Early neurodegenerative symptoms

Recommended Evaluation:
• Brain MRI
• Cognitive function assessment
• Sleep pattern analysis

Severity Level:
Mild to Moderate
"""

    else:

        return """
Neurological Analysis Complete.

Symptoms require further neurological evaluation.

Recommended Next Step:
Upload MRI scan for AI-assisted analysis.
"""