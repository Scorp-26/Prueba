from clases import (SensorAgua, SensorAire, SensorSuelo,
                    SensorRuido, SensorClima, PuntoMonitoreo, Mina)
from archivos import guardar_lectura, guardar_analisis


def crear_sensores(punto):
    """Crea los 10 sensores para un punto."""
    punto.agregar_sensor(SensorAgua("pH", "pH", 7.0, limite_min=6.0))
    punto.agregar_sensor(SensorAgua("Turbidez", "NTU", 10, limite_max=50))
    punto.agregar_sensor(SensorAgua("Hg", "µg/L", 0.5, limite_max=2.0))
    punto.agregar_sensor(SensorAire("PM2.5", "µg/m³", 10, limite_max=50))
    punto.agregar_sensor(SensorAire("PM10", "µg/m³", 20, limite_max=100))
    punto.agregar_sensor(SensorSuelo("Humedad suelo", "%", 70, limite_min=40))
    punto.agregar_sensor(SensorSuelo("Temperatura suelo", "°C", 26, limite_max=32))
    punto.agregar_sensor(SensorRuido("Ruido", "dB", 40, limite_max=70))
    punto.agregar_sensor(SensorClima("Temperatura aire", "°C", 26, limite_max=32))
    punto.agregar_sensor(SensorClima("Humedad aire", "%", 85, limite_min=60))


def main():
    mina = Mina("Mina Selva")
    cercano = PuntoMonitoreo("Punto cercano", "cercano")
    lejano = PuntoMonitoreo("Punto lejano", "lejano")
    crear_sensores(cercano)
    crear_sensores(lejano)
    mina.agregar_punto(cercano)
    mina.agregar_punto(lejano)

    ciclos = 10   # cantidad de lecturas por sensor
    for punto in mina.puntos:
        factor = 0.8 if punto.tipo == "cercano" else 0.1
        for _ in range(ciclos):
            for sensor in punto.sensores:
                lectura = sensor.simular_lectura(factor)
                sensor.agregar(lectura)
                guardar_lectura(sensor, lectura)

    # Al final, análisis por sensor
    for punto in mina.puntos:
        for sensor in punto.sensores:
            guardar_analisis(sensor)

    print("Listo. Revisa la carpeta data/")


if __name__ == "__main__":
    main()
import shutil

from clases import (SensorAgua, SensorAire, SensorSuelo,
                    SensorRuido, SensorClima, PuntoMonitoreo, Mina)
from archivos import guardar_lectura, guardar_analisis


def crear_sensores(punto):
    """Crea los 10 sensores para un punto."""
    punto.agregar_sensor(SensorAgua("pH", "pH", 7.0, limite_min=6.0))
    punto.agregar_sensor(SensorAgua("Turbidez", "NTU", 10, limite_max=50))
    punto.agregar_sensor(SensorAgua("Hg", "µg/L", 0.5, limite_max=2.0))
    punto.agregar_sensor(SensorAire("PM2.5", "µg/m³", 10, limite_max=50))
    punto.agregar_sensor(SensorAire("PM10", "µg/m³", 20, limite_max=100))
    punto.agregar_sensor(SensorSuelo("Humedad suelo", "%", 70, limite_min=40))
    punto.agregar_sensor(SensorSuelo("Temperatura suelo", "°C", 26, limite_max=32))
    punto.agregar_sensor(SensorRuido("Ruido", "dB", 40, limite_max=70))
    punto.agregar_sensor(SensorClima("Temperatura aire", "°C", 26, limite_max=32))
    punto.agregar_sensor(SensorClima("Humedad aire", "%", 85, limite_min=60))


def main():
    # Empezar siempre desde cero: evita lecturas y análisis duplicados al re-ejecutar
    shutil.rmtree("data", ignore_errors=True)

    mina = Mina("Mina Selva")
    cercano = PuntoMonitoreo("Punto cercano", "cercano")
    lejano = PuntoMonitoreo("Punto lejano", "lejano")
    crear_sensores(cercano)
    crear_sensores(lejano)
    mina.agregar_punto(cercano)
    mina.agregar_punto(lejano)

    ciclos = 10   # cantidad de lecturas por sensor
    for punto in mina.puntos:
        factor = 0.8 if punto.tipo == "cercano" else 0.1
        for _ in range(ciclos):
            for sensor in punto.sensores:
                lectura = sensor.simular_lectura(factor)
                sensor.agregar(lectura)
                guardar_lectura(sensor, lectura)

    # Al final, análisis por sensor
    for punto in mina.puntos:
        for sensor in punto.sensores:
            guardar_analisis(sensor)
        print(f"{mina.nombre} - {punto.nombre}: {len(punto.sensores)} sensores analizados")

    print("Listo. Revisa la carpeta data/")


if __name__ == "__main__":
    main()
