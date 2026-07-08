def kidney_recommendation(prediction):

    if prediction == 1:

        return """
High Risk of CKD

Recommendations:
✔ Visit a Nephrologist
✔ Kidney Function Test
✔ Serum Creatinine Test
✔ Drink Water
✔ Reduce Salt
✔ Exercise Daily
"""

    else:

        return """
Low Risk

Recommendations:
✔ Healthy Diet
✔ Regular Exercise
✔ Annual Kidney Check-up
✔ Drink Enough Water
"""