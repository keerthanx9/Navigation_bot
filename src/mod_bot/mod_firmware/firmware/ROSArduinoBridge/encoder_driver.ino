/***************************************************************
   Encoder definitions - Arduino direct quadrature
***************************************************************/

#ifdef USE_BASE
#ifdef ARDUINO_ENC_COUNTER

// Encoder positions
volatile long left_enc_pos = 0L;
volatile long right_enc_pos = 0L;

// Quadrature lookup table
static const int8_t ENC_STATES [] = {
   0,  1, -1,  0,
  -1,  0,  0,  1,
   1,  0,  0, -1,
   0, -1,  1,  0
};

/* Interrupt routine for LEFT encoder */
ISR(PCINT2_vect) {
  static uint8_t enc_last = 0;
  enc_last <<= 2;                             // shift previous state
  enc_last |= (PIND & (3 << 2)) >> 2;         // read current state
  left_enc_pos += ENC_STATES[(enc_last & 0x0F)];
}

/* Interrupt routine for RIGHT encoder */
ISR(PCINT1_vect) {
  static uint8_t enc_last = 0;
  enc_last <<= 2;
  enc_last |= (PINC & (3 << 4)) >> 4;
  right_enc_pos += ENC_STATES[(enc_last & 0x0F)];
}

/* Read encoder count */
long readEncoder(int i) {
  if (i == LEFT) return left_enc_pos;
  else return right_enc_pos;
}

/* Reset individual encoder */
void resetEncoder(int i) {
  if (i == LEFT) left_enc_pos = 0L;
  else right_enc_pos = 0L;
}

/* Reset both encoders */
void resetEncoders() {
  resetEncoder(LEFT);
  resetEncoder(RIGHT);
}

#endif
#endif
