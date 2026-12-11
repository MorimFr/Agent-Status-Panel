from dotenv import load_dotenv
load_dotenv()  # lê o .env e coloca as variáveis no ambiente

import json
import os
import time
import urllib.request

import serial

PORTA = os.environ.get("PANEL_SERIAL_PORT", "COM7")
URL = os.environ.get("PAPERCLIP_URL")
EMPRESA = os.environ.get("PAPERCLIP_COMPANY_ID")
CHAVE = os.environ.get("PAPERCLIP_KEY")
INTERVALO = 3  # segundos entre cada consulta

# nomes dos agentes no Paperclip, na ordem dos LEDs (LED 1, LED 2, LED 3...)
NOMES_AGENTES = [n.strip() for n in os.environ.get("PANEL_AGENTS", "").split(",") if n.strip()]
LEDS = {nome: i + 1 for i, nome in enumerate(NOMES_AGENTES)}

# tipos de item do Inbox que significam "o agente está esperando você"
ESPERANDO_VOCE = {"issue_thread_interaction", "approval", "decision", "review"}

NOMES_COMANDO = {"t": "aceso (trabalhando)", "e": "piscando (esperando você)", "d": "apagado"}

if not (CHAVE and URL and EMPRESA and LEDS):
    raise SystemExit("Configure PAPERCLIP_URL, PAPERCLIP_COMPANY_ID, PAPERCLIP_KEY e PANEL_AGENTS no arquivo .env (veja .env.example).")


def consultar(caminho):
    pedido = urllib.request.Request(
        f"{URL}/api/companies/{EMPRESA}/{caminho}",
        headers={"Authorization": f"Bearer {CHAVE}"},
    )
    with urllib.request.urlopen(pedido, timeout=10) as resposta:
        return json.load(resposta)


def agentes_esperando_voce():
    """Nomes dos agentes que têm algo pendente no seu Inbox."""
    nomes = set()
    for item in consultar("attention")["items"]:
        if item["sourceKind"] not in ESPERANDO_VOCE:
            continue
        requester = item.get("requester") or {}
        if requester.get("kind") == "agent":
            nomes.add(requester.get("name"))
        elif item.get("originAgentName"):
            nomes.add(item["originAgentName"])
    return nomes


arduino = serial.Serial(PORTA, 9600)
time.sleep(2)  # o Uno reinicia quando a porta abre
print(f"Painel conectado. Lendo o Paperclip a cada {INTERVALO} s (Ctrl+C para sair)")

ultimo_comando = {}

while True:
    try:
        agentes = consultar("agents")
        esperando = agentes_esperando_voce()
    except Exception as erro:
        print("Não consegui ler o Paperclip (o Tailscale está ligado?):", erro)
        time.sleep(INTERVALO)
        continue

    for agente in agentes:
        nome = agente["name"]
        status = agente["status"]
        if nome not in LEDS:
            continue  # agente sem LED no painel

        # prioridade: esperando você > trabalhando > apagado
        if nome in esperando:
            comando = "e"
        elif status == "running":
            comando = "t"
        else:
            comando = "d"

        if ultimo_comando.get(nome) == comando:
            continue  # nada mudou, não manda nada

        arduino.write(f"{LEDS[nome]}{comando}".encode())
        aviso = "  <-- ATENÇÃO: erro no agente" if status == "error" else ""
        print(f"{nome}: LED {LEDS[nome]} {NOMES_COMANDO[comando]}{aviso}")
        ultimo_comando[nome] = comando

    time.sleep(INTERVALO)
