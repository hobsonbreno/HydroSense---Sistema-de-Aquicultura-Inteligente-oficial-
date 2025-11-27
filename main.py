from machine import Pin, PWM
import time

# -------------------------------------------------
# CONFIGURAÇÃO DOS PINOS
# -------------------------------------------------

rele_L1 = Pin(2, Pin.OUT)   # Bomba 1 - Esvaziar até 25%
rele_L2 = Pin(3, Pin.OUT)   # Bomba 2 - Completar até 100%
rele_L3 = Pin(4, Pin.OUT)   # Ventilador

servo = PWM(Pin(5))
servo.freq(50)

# -------------------------------------------------
# FUNÇÕES DO SERVO
# -------------------------------------------------

def servo_ang(angle):
    min_duty = 1000
    max_duty = 9000
    duty = int(min_duty + (angle / 180) * (max_duty - min_duty))
    servo.duty_u16(duty)

def alimentar_peixes():
    print("🔄 Alimentando peixes...")
    servo_ang(0)
    time.sleep(1)
    servo_ang(180)
    time.sleep(1)
    servo_ang(0)
    print("✔ Alimentação concluída\n")

# -------------------------------------------------
# FUNÇÕES AUXILIARES
# -------------------------------------------------

def limpar_numero(valor_str):
    valor_str = valor_str.replace(",", ".")
    valor_str = valor_str.replace("%", "")
    return valor_str

def contagem(segundos):
    for s in range(segundos, 0, -1):
        print("⏳ Restando:", s, "segundos   ", end="\r")
        time.sleep(1)
    print("")  # quebra linha ao final

def separador(titulo=""):
    print("\n--------------------------------------------------")
    print("============", titulo, "============")
    print("--------------------------------------------------\n")

# -------------------------------------------------
# LOOP PRINCIPAL
# -------------------------------------------------

while True:

    separador("INSIRA OS VALORES MANUALMENTE")

    hora = input("Hora atual (HH:MM): ")

    temp = float(limpar_numero(input("Temperatura da água: ")))
    ph = float(limpar_numero(input("Valor do pH: ")))
    nivel = float(limpar_numero(input("Nível de água (0 a 100%): ")))

    separador("PROCESSANDO")

    # -------------------------------------------------
    # 1. HORÁRIO DE ALIMENTAÇÃO
    # -------------------------------------------------
    if hora == "08:00" or hora == "16:00":
        alimentar_peixes()
    else:
        print("⏰ Não é hora da alimentação.\n")

    # -------------------------------------------------
    # 2. CONTROLE DO PH → ACIONA L1 POR 60s
    # -------------------------------------------------
    if ph > 8.5:
        print("🚨 Iniciando o TPA vou esvaziar o tanque até 25% (L1)...")
        rele_L1.value(1)
        contagem(60)
        rele_L1.value(0)
        print("✔ O tanque agora está com 25% da capacidade.\n")

        # -------------------------------------------------
        # Após esvaziar: completar automaticamente
        # -------------------------------------------------
        print("💧 Completando tanque até 100% (L2)...")
        rele_L2.value(1)
        contagem(120)
        rele_L2.value(0)
        print("✔ Tanque preenchido até 100%.\n")

    else:
        print("pH dentro do padrão.\n")

    # -------------------------------------------------
    # 3. CONTROLE DE TEMPERATURA → VENTILADOR 2 MIN
    # -------------------------------------------------

    if temp > 30:
        print("🌡 Ventilador L3 acionado por 2 minutos...")
        rele_L3.value(1)
        contagem(120)
        rele_L3.value(0)
        print("✔ Ventilador desligado.\n")
    else:
        rele_L3.value(0)

    # -------------------------------------------------
    # 4. CONTROLE DO NÍVEL AUTOMÁTICO
    # -------------------------------------------------

    if nivel < 100:
        diferenca = 100 - nivel
        print("📉 O nível atual é", nivel, "% faltam", diferenca, "% para completar.")
        resp = input("Deseja completar o tanque? (s/n): ")

        if resp.lower() == "s":
            # Regra de 3
            tempo_total = 120  # 2 minutos para encher 100%
            tempo_necessario = int((diferenca / 100) * tempo_total)

            print("💧 Completando os", diferenca, "% restantes (L2)...")
            rele_L2.value(1)
            contagem(tempo_necessario)
            rele_L2.value(0)
            print("✔ Nível corrigido! Tanque agora está em 100%.\n")
        else:
            print("✔ Nível não será ajustado.\n")

    else:
        print("💧 Nível OK (100%).\n")

    # -------------------------------------------------
    # VOLTA AO MENU
    # -------------------------------------------------

    print("✔ CICLO CONCLUÍDO — reiniciando...\n")
    time.sleep(2)
