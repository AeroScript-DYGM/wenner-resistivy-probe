"""
import time
import math
from machine import Pin, ADC, PWM

# --- CONFIGURACIÓN DE HARDWARE ---
adc_m = ADC(Pin(34))  # Electrodo M (Potencial 1)
adc_n = ADC(Pin(35))  # Electrodo N (Potencial 2)
adc_b = ADC(Pin(32))  # Electrodo B + Shunt (Retorno de corriente)

for adc in (adc_m, adc_n, adc_b):
    adc.atten(ADC.ATTN_11DB)
    adc.width(ADC.WIDTH_12BIT)

led_r = PWM(Pin(25), freq=1000)
led_g = PWM(Pin(26), freq=1000)
led_b = PWM(Pin(27), freq=1000)
boton = Pin(33, Pin.IN, Pin.PULL_UP)

R_SHUNT = 1000.0      # Resistencia shunt de 1 kOhm
A_ESPACIO = 0.20      # Separación entre clavos en metros (0.20 m = 20 cm)
ARCHIVO_CSV = "lecturas.csv"
num_muestra = 0

def set_color(r, g, b):
    led_r.duty(int(r * 1023 / 255))
    led_g.duty(int(g * 1023 / 255))
    led_b.duty(int(b * 1023 / 255))

def diagnosticar_suelo(rho):
    if rho < 50:
        return "Suelo muy humedo / posible acuifero"
    elif rho < 200:
        return "Arcilla o limo humedo"
    elif rho < 1000:
        return "Arena o tierra moderadamente seca"
    else:
        return "Terreno muy seco o rocoso"

def inicializar_csv():
    try:
        with open(ARCHIVO_CSV, "r"):
            pass
    except OSError:
        with open(ARCHIVO_CSV, "w") as f:
            f.write("muestra,espaciamiento_m,delta_v,corriente_ma,resistividad_ohm_m,diagnostico\n")

def leer_voltaje(adc):
    suma = 0
    for _ in range(30):
        suma += adc.read()
        time.sleep_ms(2)
    return ((suma / 30.0) / 4095.0) * 3.3

def tomar_medicion():
    global num_muestra
    set_color(255, 100, 0)  # Naranja: midiendo
    vm = leer_voltaje(adc_m)
    vn = leer_voltaje(adc_n)
    vb = leer_voltaje(adc_b)
    
    dv = abs(vm - vn)
    corriente_a = vb / R_SHUNT
    corriente_ma = corriente_a * 1000.0
    
    if corriente_a < 0.00005:
        set_color(255, 0, 0)  # Rojo: circuito abierto
        print("ERROR,circuito_abierto")
        return
    
    num_muestra += 1
    resistencia = dv / corriente_a
    rho = 2 * math.pi * A_ESPACIO * resistencia
    diag = diagnosticar_suelo(rho)
    
    # Guardar respaldo interno para campo (Power Bank)
    try:
        with open(ARCHIVO_CSV, "a") as f:
            f.write(f"{num_muestra},{A_ESPACIO},{dv:.4f},{corriente_ma:.3f},{rho:.2f},{diag}\n")
    except Exception:
        pass
    
    set_color(0, 255, 0)  # Verde: medición válida
    # Enviar trama exacta que espera lectura_sensor.py en VS Code
    print(f"DATA,{num_muestra},{dv:.4f},{corriente_ma:.3f},{rho:.2f},{diag}")

# --- ARRANQUE ---
inicializar_csv()
set_color(180, 0, 255)  # Morado neón: listo para medir

estado_mostrado = False

while True:
    if boton.value() == 0:
        time.sleep_ms(50)
        if boton.value() == 0:
            if not estado_mostrado:
                tomar_medicion()
                estado_mostrado = True
            else:
                set_color(180, 0, 255)
                estado_mostrado = False
            while boton.value() == 0:
                time.sleep_ms(10)
    time.sleep_ms(20)
    """