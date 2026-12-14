
# A4988 Bipolar Stepper Motor Control

## Project Description
This project uses an Arduino Uno, an A4988 stepper motor driver, and a bipolar stepper motor. It controls the motor's direction and rotation using STEP pulses and the DIR pin.

## Objectives
- Learn how to control a bipolar stepper motor.
- Understand STEP pulses.
- Understand how the DIR pin changes motor direction.
- Observe how changing the number of steps affects rotation.

## Components
1. Arduino Uno
2. A4988 stepper motor driver
3. Bipolar stepper motor
4. Jumper wires

## Circuit Connections

| A4988 Pin | Connection |
|---|---|
| VDD | Arduino 5V |
| GND | Arduino GND |
| STEP | Arduino D3 |
| DIR | Arduino D4 |
| ENABLE | Arduino D5 |
| RESET | SLEEP |
| MS1 | GND |
| MS2 | GND |
| MS3 | GND |
| 1A, 1B, 2A, 2B | Stepper motor coil connections |

RESET and SLEEP are connected together and held HIGH.

The Wokwi simulation does not require an external motor supply for VMOT.

## How It Works
1. The Arduino sends STEP pulses to the A4988 driver.
2. The DIR pin determines the motor's direction.
3. The ENABLE pin activates the motor driver.
4. The A4988 controls the stepper motor coils.
5. The number of STEP pulses determines the amount of rotation.

## Modification Challenge
The number of steps was changed to observe how it affects the motor's rotation.

Custom movement sequence:
- 200 steps clockwise
- 200 steps counterclockwise
- 100 steps clockwise

## Expected Test Observations
- Motor rotates clockwise.
- Motor rotates counterclockwise.
- STEP pulses are generated.
- DIR changes direction.
- 200 steps produce approximately one full revolution in full-step mode.

## Files Included
- diagram.json - Wokwi circuit layout
- sketch.ino - Arduino program
- app.py - Streamlit simulation
- README.md - Project documentation

## How to Run the Streamlit App
1. Install Streamlit using `pip install streamlit`.
2. Open the project folder.
3. Run `streamlit run app.py`.

## Troubleshooting
- Use the Wokwi A4988 and bipolar stepper motor components.
- Make sure RESET is HIGH.
- Connect RESET to SLEEP.
- Check the four motor coil connections.
- Keep MS1, MS2, and MS3 LOW for full-step operation.
- Check STEP, DIR, and ENABLE connections.

**Note:** The Streamlit app is a visual simulation only. The Arduino sketch controls the actual motor in Wokwi.
