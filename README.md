📘 README – Sistema Embarcado de Automação para Alimentação e Tratamento de Água em Viveiros
📌 Descrição do Projeto

Este projeto implementa um sistema embarcado completo, baseado no Raspberry Pi Pico, para automatizar processos essenciais em tanques de criação de peixes e camarões, incluindo:

Alimentação automática em horários programados (08:00 e 16:00)

Controle de pH com TPA automática (Troca Parcial de Água)

Controle de temperatura com acionamento de ventilador

Controle do nível da água com enchimento automático

Opção de operação manual

Testes com entradas manuais para simulação

O sistema utiliza relés, servo motor, sensores externos e lógica embarcada escrita em MicroPython.

⚙️ Funcionalidades Principais
🐟 1. Alimentação Automática

O sistema aciona um servo motor de 9g.

Gira de 0° → 180° → 0° para liberar ração.

Horários programados:

08:00

16:00

🌡️ 2. Controle de Temperatura

Se a temperatura ultrapassar 30 °C:

Ventilador (L3) é acionado.

Permanece ligado por 2 minutos.

Exibe contagem regressiva dinâmica na tela.

💧 3. Controle de Nível da Água

Se o nível for < 100%, o sistema pergunta:

"O nível está em X%. Deseja completar?"

Se SIM:

Aciona o relé L2 (Bomba 2)

Usa regra de 3 para calcular o tempo proporcional necessário para completar

Exibe contagem regressiva

⚠️ 4. Controle de pH e Troca Parcial (TPA)

Se o pH ultrapassar o limite configurado (ex.: 8.5):

Aciona L1 (bomba de esvaziamento)

Mantém ligada por 1 minuto

Ao terminar, aciona L2 para enchimento por 2 minutos

Ambos exibem contagem regressiva

🎛️ 5. Entradas Manuais para Teste

O sistema permite simular valores digitando:

Hora (08:00 ou 16:00)

Temperatura

pH

Nível da água

🔌 Hardware Utilizado
🧩 1. Raspberry Pi Pico

Microcontrolador principal

Porta USB para carregamento do firmware MicroPython

⚡ 2. Módulo Relé 8 canais (5 V)

Canais usados:

Canal	Função
L1	Bomba para esvaziar até 25%
L2	Bomba para completar até 100%
L3	Ventilador
L4	Reserva / expansão
🔧 Alimentação Elétrica
Relé	Pico
DC+	5V (VIN)
DC−	GND
🔄 Fluxo de Operação Geral
1️⃣ Usuário insere os valores (modo simulação)
2️⃣ O sistema valida e processa:

Alimentação pelo horário

Temperatura alta → Ventilador

pH alto → TPA automática

Nível baixo → Pergunta antes de completar

3️⃣ Cada ação possui contagem regressiva dinâmica
4️⃣ Ao terminar, retorna automaticamente ao menu principal
🗂️ Estrutura do Código
main.py
│
├── Configuração dos pinos (relés e servo)
├── Funções utilitárias
│     ├── limpar_numero()
│     ├── contagem()
│
├── Funções de operação
│     ├── alimentar_peixes()
│     ├── esvaziar_tanque()
│     ├── completar_tanque()
│     ├── acionar_ventilador()
│
└── Loop principal
      ├── Entrada manual
      ├── Tomada de decisão
      └── Execução dos módulos

🛠️ Instalação
1. Instale MicroPython no Raspberry Pi Pico

Baixe o firmware UF2 do site oficial MicroPython

Conecte o Pico segurando BOOTSEL

Copie o firmware

2. Transferindo o Código

Utilize:

Thonny (recomendado)

rshell

mpremote

Salve como:

main.py

🧪 Modo Teste

Ao rodar o código, o sistema pedirá:

Hora atual (HH:MM):
Temperatura da água:
Valor do pH:
Nível da água (0 a 100%):


Você pode testar diversos cenários digitando valores diferentes.

🚀 Expansões Futuras

Aplicativo web/dashboard

Comunicação Wi-Fi via ESP01 ou Pico-W

Registro histórico de medições

Controle remoto via smartphone

Integração com sensores reais (DS18B20, PH4502C, ultrassônico, boia, etc.)

📝 Licença

Este projeto pode ser utilizado livremente para fins educacionais, pessoais e comerciais, desde que mantidas as devidas referências ao autor.
