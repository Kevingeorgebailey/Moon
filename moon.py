# app.py — Weight on the Moon (and other worlds)
import streamlit as st
import pandas as pd

EARTH_G = 9.81  # N/kg

# Ordered so the table/chart look tidy
BODIES = [
    ("Moon", 1.622),
    ("Mercury", 3.70),
    ("Venus", 8.87),
    ("Mars", 3.711),
    ("Jupiter", 24.79),
    ("Saturn", 10.44),
    ("Uranus", 8.69),
    ("Neptune", 11.15),
]

st.set_page_config(page_title="Weight on the Moon Calculator", page_icon="🌕", layout="centered")
st.title("🌕 Weight on the Moon (and other worlds)")

st.write(
    "Enter your **Earth weight (kg)** as shown on a bathroom scale. "
    "We’ll show the *kg-equivalent* you’d see on a scale elsewhere, using "
    r"$\text{kg}_\text{elsewhere} = \text{kg}_\text{Earth} \times \frac{g_\text{body}}{g_\text{Earth}}$."
)

weight_earth_kg = st.number_input("Your weight on Earth (kg)", min_value=0.0, step=0.1, value=75.0)
precision = st.slider("Decimal places", 0, 4, 2)

# Choose a single body or "All"
choices = ["All"] + [name for name, _ in BODIES]
selection = st.selectbox("Choose a celestial body", choices, index=0)

def kg_equivalent(weight_kg_on_earth: float, g_body: float) -> float:
    return weight_kg_on_earth / EARTH_G * g_body

if selection == "All":
    results = []
    for name, g in BODIES:
        results.append({"Body": name, "kg-equivalent": round(kg_equivalent(weight_earth_kg, g), precision)})
    df = pd.DataFrame(results).set_index("Body")
    st.subheader("Results")
    st.dataframe(df)
    st.bar_chart(df)  # quick visual
else:
    g = dict(BODIES)[selection]
    value = kg_equivalent(weight_earth_kg, g)
    st.subheader("Result")
    st.metric(label=f"On {selection}", value=f"{value:.{precision}f} kg")

with st.expander("Assumptions & notes"):
    st.markdown(
        "- This shows the **scale reading in kg** on each body, not force in newtons.\n"
        f"- Uses Earth gravity **{EARTH_G} N/kg** and standard surface gravities for each body.\n"
        "- Atmosphere, latitude and elevation variations are ignored."
    )
