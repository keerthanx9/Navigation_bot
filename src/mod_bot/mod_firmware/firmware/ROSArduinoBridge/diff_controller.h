/***************************************************************
   Differential drive PID controller
***************************************************************/

/* PID setpoint info for a motor */
typedef struct {
  double TargetTicksPerFrame;  // target speed in ticks/frame
  long Encoder;                // current encoder count
  long PrevEnc;                // last encoder count
  int PrevInput;               // last input (for derivative)
  int ITerm;                   // integrated term
  long output;                 // last motor command
} SetPointInfo;

/* PID controllers for left and right motors */
SetPointInfo leftPID, rightPID;

/* PID parameters */
int Kp = 20;
int Kd = 12;
int Ki = 0;
int Ko = 50;

/* Motion state */
unsigned char moving = 0;

/* Reset PID values */
void resetPID() {
  leftPID.TargetTicksPerFrame = 0.0;
  leftPID.Encoder = readEncoder(LEFT);
  leftPID.PrevEnc = leftPID.Encoder;
  leftPID.output = 0;
  leftPID.PrevInput = 0;
  leftPID.ITerm = 0;

  rightPID.TargetTicksPerFrame = 0.0;
  rightPID.Encoder = readEncoder(RIGHT);
  rightPID.PrevEnc = rightPID.Encoder;
  rightPID.output = 0;
  rightPID.PrevInput = 0;
  rightPID.ITerm = 0;
}

/* Compute PID for one motor */
void doPID(SetPointInfo *p) {
  long Perror;
  long output;
  int input;

  input = p->Encoder - p->PrevEnc;            // ticks/frame
  Perror = p->TargetTicksPerFrame - input;    // error

  output = (Kp * Perror - Kd * (input - p->PrevInput) + p->ITerm) / Ko;
  p->PrevEnc = p->Encoder;

  output += p->output;

  // Saturate output, stop integrating if saturated
  if (output >= MAX_PWM) output = MAX_PWM;
  else if (output <= -MAX_PWM) output = -MAX_PWM;
  else p->ITerm += Ki * Perror;

  p->output = output;
  p->PrevInput = input;
}

/* Update both motor PIDs */
void updatePID() {
  leftPID.Encoder = readEncoder(LEFT);
  rightPID.Encoder = readEncoder(RIGHT);
  
  if (!moving) {
    // Reset once when stopping to avoid spikes on restart
    if (leftPID.PrevInput != 0 || rightPID.PrevInput != 0) resetPID();
    return;
  }

  doPID(&rightPID);
  doPID(&leftPID);

  setMotorSpeeds(leftPID.output, rightPID.output);
}
