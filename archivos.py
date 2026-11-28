import os
import statistics


def ruta_sensor(sensor):
    """Devuelve la ruta del archivo .txt de un sensor (no crea nada en disco)."""
    nombre = sensor.variable.replace(" ", "_").replace(".", "").replace("/", "")
    return f"data/{sensor.punto}/{nombre}.txt"


def guardar_lectura(sensor, lectura):
    ruta = ruta_sensor(sensor)
    nuevo = not os.path.exists(ruta)
    if nuevo:
        # La carpeta solo se crea la primera vez que se escribe en este sensor
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "a", encoding="utf-8") as f:
        if nuevo:
            f.write(f"SENSOR: {sensor.variable} | PUNTO: {sensor.punto} | UNIDAD: {sensor.unidad}\n")
            f.write(f"LINEA BASE: {sensor.linea_base} | MIN: {sensor.limite_min} | MAX: {sensor.limite_max}\n")
            f.write("-" * 50 + "\n")
            f.write("fecha | valor\n")
        f.write(f"{lectura.fecha.strftime('%Y-%m-%d %H:%M:%S')} | {lectura.valor}\n")


def guardar_analisis(sensor):
    ruta = ruta_sensor(sensor)
    valores = [l.valor for l in sensor.lecturas]
    if not valores:
        return

    promedio = statistics.mean(valores)
    desviacion = statistics.pstdev(valores) if len(valores) > 1 else 0
    alertas = sum(1 for l in sensor.lecturas if sensor.evaluar(l) is not None)

    # "is not None" para que un límite de 0 también cuente como límite válido
    if sensor.limite_max is not None and max(valores) > sensor.limite_max:
        estado = "CRITICO"
    elif sensor.limite_min is not None and min(valores) < sensor.limite_min:
        estado = "CRITICO"
    else:
        estado = "NORMAL"

    with open(ruta, "a", encoding="utf-8") as f:
        f.write("-" * 50 + "\n")
        f.write("ANALISIS FINAL\n")
        f.write(f"Total de lecturas: {len(valores)}\n")
        f.write(f"Promedio: {promedio:.2f}\n")
        f.write(f"Minimo: {min(valores):.2f}\n")
        f.write(f"Maximo: {max(valores):.2f}\n")
        f.write(f"Desviacion estandar: {desviacion:.2f}\n")
        f.write(f"Alertas generadas: {alertas}\n")
        f.write(f"Estado final: {estado}\n")
