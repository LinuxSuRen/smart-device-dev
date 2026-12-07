#include <Wire.h>

void setup() {
  Serial.begin(115200);
  Wire.begin(D2, D1);
  Serial.println("\nESP8266 I2C scanner (SDA=D2, SCL=D1)");
}

void loop() {
  int found = 0;
  for (uint8_t address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    if (Wire.endTransmission() == 0) {
      Serial.printf("I2C device found at 0x%02X\n", address);
      found++;
    }
  }

  if (found == 0) {
    Serial.println("No I2C devices found");
  }
  Serial.println("Scan complete\n");
  delay(5000);
}
