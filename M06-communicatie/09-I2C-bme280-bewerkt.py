from time import sleep

def meet_gemiddelde(sensor, aantal=5):
    if aantal < 1:
        raise ValueError("Het aantal metingen moet minstens 1 zijn")
    som_t = som_p = som_h = 0
    for _ in range(aantal):
        t, p, h = sensor.read()
        som_t += t
        som_p += p
        som_h += h
        sleep(0.1)
    return som_t / aantal, som_p / aantal, som_h / aantal
