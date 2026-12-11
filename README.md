# Agent Status Panel

Painel físico de LEDs que mostra, em tempo real, o que cada agente de IA está fazendo no [Paperclip](https://github.com/paperclipai/paperclip).

| LED      | Significado                      |
|----------|----------------------------------|
| Aceso    | agente trabalhando               |
| Piscando | agente esperando sua resposta    |
| Apagado  | agente parado                    |

![Montagem na protoboard](docs/hardware/protoboard.png)

## Como funciona

```
Paperclip (API)  →  host/painel_paperclip.py  →  USB/serial  →  Arduino Uno  →  LEDs
```

1. O script Python consulta a API do Paperclip a cada 3 segundos:
   - `/agents`: o `status` de cada agente (`running` = trabalhando);
   - `/attention`: itens pendentes no Inbox (perguntas, aprovações, revisões).
2. Quando um estado muda, manda um comando de duas letras pela serial (ex.: `2e`).
3. O Arduino acende, apaga ou pisca o LED do agente.

Prioridade: esperando você > trabalhando > apagado.

## Estrutura

```
arduino/painel/painel.ino      código do Arduino Uno
host/painel_paperclip.py       ponte Paperclip → Arduino
host/requirements.txt          dependências Python
test/agentes_simulados.py      simulador: estados aleatórios, sem Paperclip
docs/hardware/                 montagem, esquemático e lista de componentes
```

## Hardware

- [Esquemático (PDF)](docs/hardware/esquematico.pdf)
- [Lista de componentes](docs/hardware/lista-componentes.md)

Cada agente: pino digital → LED (perna longa) → LED (perna curta) → resistor 220 Ω → GND.

| Agente    | Pino | LED      |
|-----------|------|----------|
| CEO       | 2    | vermelho |
| Marketing | 3    | azul     |
| QA        | 4    | laranja  |

## Como rodar

1. **Arduino:** abra `arduino/painel/painel.ino` na Arduino IDE e faça o upload para o Uno.
   Teste no Monitor Serial (9600 baud) com `1t`, `2e`, `3d`. Depois feche o Monitor Serial.
2. **Dependências:**
   ```powershell
   pip install -r host/requirements.txt
   ```
3. **Configuração:** copie `.env.example` para `.env` e preencha.
   Em `PANEL_AGENTS`, coloque os nomes dos seus agentes no Paperclip, na ordem dos LEDs.
   A chave é uma Board API key do Paperclip (`pcp_board_...`), de preferência restrita à empresa.
4. **Rodar:**
   ```powershell
   python host/painel_paperclip.py
   ```
   Para testar sem o Paperclip: `python test/agentes_simulados.py`.

## Segurança

- O `.env` está no `.gitignore`: nunca faça commit da chave.
- O Paperclip fica acessível só pela VPN; o painel apenas lê a API, não expõe nada.

## Próximos passos

- [ ] LED vermelho para agente com erro
- [ ] ESP32 com Wi-Fi + MQTT, sem depender do notebook
