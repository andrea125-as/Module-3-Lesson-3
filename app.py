
import streamlit as st

st.set_page_config(
    page_title="A4988 Stepper Motor Control",
    page_icon="⚙️",
    layout="centered"
)

st.title("⚙️ A4988 Stepper Motor Control")
st.write("Simulate controlling a bipolar stepper motor.")

st.subheader("Motor Settings")

steps = st.slider(
    "Number of steps",
    min_value=0,
    max_value=400,
    value=200,
    step=10
)

direction = st.selectbox(
    "Select motor direction",
    ["Clockwise", "Counterclockwise"]
)

rotation = steps / 200 * 360

st.metric("Selected Steps", steps)
st.metric("Approximate Rotation", f"{rotation:.1f}°")

st.write(f"**Direction:** {direction}")

if steps == 200:
    st.success("Approximately one full revolution.")
elif steps == 100:
    st.info("Approximately half a revolution.")
elif steps == 0:
    st.warning("No movement selected.")
else:
    st.info("The motor rotation changes according to the selected step count.")

st.divider()

st.subheader("Expected Observations")
st.write("- STEP pulses control the amount of movement.")
st.write("- DIR determines the direction.")
st.write("- 200 steps produce approximately one full revolution.")
st.write("- Fewer steps produce less rotation.")

st.caption(
    "This is a visual simulation only. "
    "It does not directly control a physical Arduino motor."
)
