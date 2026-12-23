# Pediatric cardiac dashboard 1: patient overview

![Pediatric cardiac dashboard 1: patient overview](Dashboard_1.png)

Shows one patient at a time: complications, other conditions, surgery times, and how their shunt size compares with the rest of the group.

**Demo data:** every patient in `synthetic_patients.csv` is made up with a random number generator. It isn't copied from or based on real patient records.

## Run it

```
pip install -r requirements.txt
streamlit run team1.py
```

## Notes

- Built with Python, Streamlit, pandas and Plotly as part of undergraduate research at Texas A&M.
- The risk score on the gauge is a fixed placeholder. It isn't calculated from the patient.
- This is a design demo. It isn't a medical tool and shouldn't be used for care decisions.
