
const int STEP_PIN = 3;
const int DIR_PIN = 4;
const int ENABLE_PIN = 5;

void moveMotor(int steps, bool direction) {
  digitalWrite(DIR_PIN, direction);

  for (int i = 0; i < steps; i++) {
    digitalWrite(STEP_PIN, HIGH);
    delayMicroseconds(1000);

    digitalWrite(STEP_PIN, LOW);
    delayMicroseconds(1000);
  }
}

void setup() {
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(ENABLE_PIN, OUTPUT);

  // A4988 ENABLE is active LOW
  digitalWrite(ENABLE_PIN, LOW);
}

void loop() {
  // Clockwise: 200 steps
  moveMotor(200, HIGH);
  delay(1000);

  // Counterclockwise: 200 steps
  moveMotor(200, LOW);
  delay(1000);

  // Modified challenge: 100 steps clockwise
  moveMotor(100, HIGH);
  delay(1000);
}
