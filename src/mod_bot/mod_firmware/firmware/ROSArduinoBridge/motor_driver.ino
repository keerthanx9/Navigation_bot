/***************************************************************
   Motor driver definitions - MDD10A only
***************************************************************/

#ifdef USE_BASE
#ifdef MDD10A_MOTOR_DRIVER

void initMotorController() {
  // Set all MDD10A pins as outputs
  pinMode(M1_DIR, OUTPUT);
  pinMode(M1_PWM, OUTPUT);
  pinMode(M2_DIR, OUTPUT);
  pinMode(M2_PWM, OUTPUT);

  // Stop motors at startup
  analogWrite(M1_PWM, 0);
  analogWrite(M2_PWM, 0);
}

void setMotorSpeed(int i, int spd) {
  // Direction flag: 0 = forward, 1 = reverse
  bool reverse = false;

  // Handle reverse speeds
  if (spd < 0) {
    spd = -spd;        // make speed positive
    reverse = true;    // mark as reverse
  }

  // Limit to PWM range
  if (spd > 255) spd = 255;

  // Control the correct motor
  if (i == LEFT) {
    digitalWrite(M1_DIR, reverse);
    analogWrite(M1_PWM, spd);
  } 
  else if (i == RIGHT) {
    digitalWrite(M2_DIR, reverse);
    analogWrite(M2_PWM, spd);
  }
}

void setMotorSpeeds(int leftSpeed, int rightSpeed) {
  setMotorSpeed(LEFT, leftSpeed);
  setMotorSpeed(RIGHT, rightSpeed);
}

#endif
#endif
