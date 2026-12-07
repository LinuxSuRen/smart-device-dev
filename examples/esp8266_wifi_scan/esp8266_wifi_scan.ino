#include <ESP8266WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.disconnect();
  delay(100);
  Serial.println("ESP8266 Wi-Fi scan");
}

void loop() {
  Serial.println("Scanning...");
  int count = WiFi.scanNetworks();

  if (count == 0) {
    Serial.println("No networks found");
  } else {
    for (int i = 0; i < count; i++) {
      Serial.printf("%2d: %s (%d dBm)%s\n",
                    i + 1,
                    WiFi.SSID(i).c_str(),
                    WiFi.RSSI(i),
                    WiFi.encryptionType(i) == ENC_TYPE_NONE ? " open" : "");
    }
  }

  WiFi.scanDelete();
  delay(5000);
}
