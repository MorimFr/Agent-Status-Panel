// Agent Status Panel - Arduino Uno
//
// Um LED por agente. Comandos pela serial (9600 baud): <agente><estado>
//   agente: 1, 2 ou 3
//   estado: t = trabalhando (aceso)
//           e = esperando voce (piscando)
//           d = parado/terminou (apagado)
//   Exemplos: 1t   2e   3d

const int NUM_AGENTES = 3;
const int LEDS[NUM_AGENTES] = {2, 3, 4};     // pino de cada agente

char estados[NUM_AGENTES] = {'d', 'd', 'd'};  // todos comecam apagados
int agenteEscolhido = -1;                     // agente do comando atual

unsigned long ultimaPiscada = 0;
bool piscaAceso = false;

void setup() {
  for (int i = 0; i < NUM_AGENTES; i++) {
    pinMode(LEDS[i], OUTPUT);
  }
  Serial.begin(9600);
  Serial.println("Comando: numero do agente + estado. Ex.: 1t, 2e, 3d");
}

void loop() {
  // 1. Le o comando, uma letra de cada vez
  if (Serial.available() > 0) {
    char c = Serial.read();
    if (c >= '1' && c <= '3') {
      agenteEscolhido = c - '1';             // '1' vira 0, '2' vira 1, '3' vira 2
    } else if ((c == 't' || c == 'e' || c == 'd') && agenteEscolhido >= 0) {
      estados[agenteEscolhido] = c;
      Serial.print("Agente ");
      Serial.print(agenteEscolhido + 1);
      Serial.print(": ");
      Serial.println(c);
      agenteEscolhido = -1;
    }
  }

  // 2. Cronometro unico de pisca, compartilhado por todos
  if (millis() - ultimaPiscada >= 500) {
    ultimaPiscada = millis();
    piscaAceso = !piscaAceso;
  }

  // 3. Atualiza cada LED conforme o estado do seu agente
  for (int i = 0; i < NUM_AGENTES; i++) {
    if (estados[i] == 't') {
      digitalWrite(LEDS[i], HIGH);
    } else if (estados[i] == 'e') {
      digitalWrite(LEDS[i], piscaAceso ? HIGH : LOW);
    } else {
      digitalWrite(LEDS[i], LOW);
    }
  }
}
