"""Simula os agentes mandando estados aleatórios para o painel.

Útil para testar o circuito e o código do Arduino sem depender do Paperclip.
"""
from dotenv import load_dotenv
load_dotenv()

import os
import random
import time

import serial

PORTA = os.environ.get("PANEL_SERIAL_PORT", "COM7")

arduino = serial.Serial(PORTA, 9600)
time.sleep(2)  # o Uno reinicia quando a porta abre; espera ele ligar

NOMES = os.environ.get("PANEL_AGENTS", "CEO,Marketing,QA").split(",")
AGENTES = {i + 1: nome.strip() for i, nome in enumerate(NOMES)}
ESTADOS = {"t": "trabalhando", "e": "esperando você", "d": "terminou"}

while True:
    agente = random.choice(list(AGENTES))
    estado = random.choice(list(ESTADOS))
    arduino.write(f"{agente}{estado}".encode())   # manda, por exemplo, "2e"
    print(f"{AGENTES[agente]} -> {ESTADOS[estado]}")
    time.sleep(3)
