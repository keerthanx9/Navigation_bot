/***************************************************************
   Motor driver function definitions - MDD10A
***************************************************************/

#ifdef MDD10A_MOTOR_DRIVER
  // Motor 1 (LEFT)
  #define M1_PWM 10  // PWM-capable pin
  #define M1_DIR 6

  // Motor 2 (RIGHT)
  #define M2_PWM 9   // PWM-capable pin
  #define M2_DIR 5
#endif

// Function prototypes
void initMotorController();
void setMotorSpeed(int i, int spd);
void setMotorSpeeds(int leftSpeed, int rightSpeed);
