import matplotlib.pyplot as plt

class SimuladorContext:
    def __init__(self, limite_tokens=200000):   # ← Valor real de Claude 3.5 Sonnet
        self.mensajes = []
        self.tokens_total = 0
        self.limite_tokens = limite_tokens
        self.historial_tokens = []
    
    def agregar_mensaje(self, rol, contenido):
        # Estimación aproximada de tokens (mejorada)
        tokens = len(contenido) // 3 + 15
        
        self.mensajes.append({
            "rol": rol, 
            "contenido": contenido[:70] + "..." if len(contenido) > 70 else contenido
        })
        
        self.tokens_total += tokens
        self.historial_tokens.append(self.tokens_total)
        
        print(f"✅ {rol} → +{tokens} tokens")
        
        # === LÓGICA DE ALERTAS ===
        self.verificar_limite()
        self.mostrar_estado()
    
    def verificar_limite(self):
        porcentaje = (self.tokens_total / self.limite_tokens) * 100
        
        if self.tokens_total > self.limite_tokens:
            print("🚨 ¡SE PASÓ EL LÍMITE! 🚨")
            print(f"   Tokens actuales: {self.tokens_total:,} / {self.limite_tokens:,} "
                  f"({porcentaje:.1f}%)")
        elif porcentaje >= 90:
            print("⚠️  ¡LLEGANDO AL LÍMITE! ⚠️")
            print(f"   Estás usando el {porcentaje:.1f}% del context window")
        else:
            print("✅ Context window en niveles seguros")
    
    def mostrar_estado(self):
        porcentaje = (self.tokens_total / self.limite_tokens) * 100
        print(f"📊 Tokens: {self.tokens_total:,} / {self.limite_tokens:,}  →  {porcentaje:.1f}%")
        print("-" * 70)
    
    def graficar(self):
        plt.figure(figsize=(14, 6))

        # Gráfico 1: Evolución temporal
        plt.subplot(1, 2, 1)
        plt.plot(self.historial_tokens, marker='o', color='blue', linewidth=2.5, markersize=5)
        plt.axhline(y=self.limite_tokens, color='red', linestyle='--', linewidth=2, label=f'Límite ({self.limite_tokens:,})')
        plt.axhline(y=self.limite_tokens * 0.9, color='orange', linestyle='--', linewidth=2, label='90% (Alerta)')
        
        plt.title('Evolución del Context Window', fontsize=14, fontweight='bold')
        plt.xlabel('Número de mensajes enviados')
        plt.ylabel('Tokens utilizados')
        plt.legend()
        plt.grid(True)

        # Gráfico 2: Barra de porcentaje
        plt.subplot(1, 2, 2)
        porcentaje_usado = (self.tokens_total / self.limite_tokens) * 100
        porcentaje_libre = 100 - porcentaje_usado
        
        colores = ['#e74c3c' if porcentaje_usado > 100 else '#f39c12' if porcentaje_usado >= 90 else '#2ecc71']
        
        plt.bar(['Usados', 'Libres'], [porcentaje_usado, porcentaje_libre], 
                color=['#e74c3c', '#2ecc71'])
        plt.title('Porcentaje de Uso del Context Window', fontsize=14, fontweight='bold')
        plt.ylabel('Porcentaje (%)')
        
        plt.text(0, porcentaje_usado + 2, f"{porcentaje_usado:.1f}%", ha='center', 
                fontsize=12, fontweight='bold')
        plt.text(1, porcentaje_libre + 2, f"{porcentaje_libre:.1f}%", ha='center', 
                fontsize=12, fontweight='bold')
        
        plt.ylim(0, 105)
        plt.tight_layout()
        plt.show()


# ====================== PRUEBA ======================

sim = SimuladorContext(limite_tokens=200000)

print("🚀 Simulador de Context Window - Claude 3.5 Sonnet\n")

sim.agregar_mensaje("system", "Eres un asistente útil especializado en programación.")
sim.agregar_mensaje("user", "Hola, quiero aprender Python desde cero.")

# Agregamos muchos mensajes para llegar al límite
for i in range(80):
    texto = f"Esta es la pregunta número {i+1}. Quiero que me expliques con detalle conceptos de Python, " \
            f"funciones, bucles, clases, decoradores, manejo de errores y cómo se relacionan con el " \
            f"desarrollo web usando Django y FastAPI."

    sim.agregar_mensaje("user", texto)

    # Pausa visual cada 300 mensajes para no saturar la salida
    if (i + 1) % 300 == 0:
        print(f"   → Llevas {i+1} mensajes agregados...\n")

print("\n📈 Generando gráficos...")
sim.graficar()