import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Función para graficar Fourier
# ==============================
def graficar_fourier(t, x, titulo):
    N = len(x)
    X_f = np.fft.fft(x)             # Transformada de Fourier
    freqs = np.fft.fftfreq(N, d=t[1]-t[0])  # Eje de frecuencias

    # Magnitud y fase
    magnitud = np.abs(X_f)
    fase = np.angle(X_f)

    # Graficar señal en el tiempo
    plt.figure(figsize=(12,6))
    plt.subplot(3,1,1)
    plt.plot(t, x)
    plt.title(f"{titulo} en el dominio del tiempo")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.grid(True)

    # Graficar magnitud
    plt.subplot(3,1,2)
    plt.stem(freqs, magnitud)
    plt.title(f"Magnitud de la Transformada de Fourier de {titulo}")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("|X(f)|")
    plt.grid(True)

    # Graficar fase
    plt.subplot(3,1,3)
    plt.stem(freqs, fase)
    plt.title(f"Fase de la Transformada de Fourier de {titulo}")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("Fase (rad)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# ==============================
# 1. Señal Senoidal
# ==============================
t = np.linspace(0, 1, 500)
x_seno = np.sin(2 * np.pi * 5 * t)   # Senoidal de 5 Hz
graficar_fourier(t, x_seno, "Señal Senoidal")

# ==============================
# 2. Pulso rectangular
# ==============================
t = np.linspace(-1, 1, 500)
x_pulso = np.where(np.abs(t) <= 0.3, 1.0, 0.0)  # Pulso de ancho 0.6
graficar_fourier(t, x_pulso, "Pulso Rectangular")

# ==============================
# 3. Función Escalón Unitario
# ==============================
t = np.linspace(-1, 1, 500)
x_escalon = np.where(t >= 0, 1.0, 0.0)
graficar_fourier(t, x_escalon, "Escalón Unitario")
