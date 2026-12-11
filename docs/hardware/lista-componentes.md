# Lista de componentes

| Ref.  | Qtd | Componente              | Ligação                | Agente    |
|-------|-----|-------------------------|------------------------|-----------|
| U1    | 1   | Arduino Uno R3          | USB no computador      | —         |
| —     | 1   | Protoboard 400 furos    | —                      | —         |
| D1    | 1   | LED vermelho            | pino 2 → R1 → GND      | CEO       |
| D2    | 1   | LED azul                | pino 3 → R2 → GND      | Marketing |
| D3    | 1   | LED laranja             | pino 4 → R3 → GND      | QA        |
| R1–R3 | 3   | Resistor 220 Ω          | em série com cada LED  | —         |
| —     | 7   | Jumpers macho-macho     | 3 sinal, 4 GND         | —         |

## Estados do LED

| LED      | Significado                                  |
|----------|----------------------------------------------|
| Aceso    | agente trabalhando (`running`)               |
| Piscando | esperando sua resposta (item no Inbox)       |
| Apagado  | agente parado (`idle`)                       |

## Por que 220 Ω

(5 V − ~2 V do LED) ÷ 0,015 A ≈ 200 Ω → 220 Ω é o valor comercial mais próximo acima.
Faixas de cor: vermelho, vermelho, marrom.
