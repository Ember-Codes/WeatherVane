import time
import requests
import board

from adafruit_bme280 import basic

SERVER_URL = "http://192.168.1.200:8000"
DEVICE_ID = 1

CONFIG_REFRESH_SECONDS = 300
ERROR_RETRY_SECONDS = 60

i2c = board.I2C()

sensor = basic.Adafruit_BME280_I2C(
    i2c,
    address=0x77
)

def c_to_f(celsius):
    return (celsius * 9 / 5) + 32


def get_config():
    response = requests.get(
        f"{SERVER_URL}/devices/{DEVICE_ID}/config/",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


def send_heartbeat():
    response = requests.post(
        f"{SERVER_URL}/devices/{DEVICE_ID}/heartbeat/",
        timeout=10
    )

    response.raise_for_status()


def send_reading():
    temp_f = c_to_f(sensor.temperature)

    payload = {
        "device": DEVICE_ID,
        "temperature": round(temp_f, 1),
        "humidity": round(sensor.humidity, 1),
        "pressure": round(sensor.pressure, 1),
    }

    response = requests.post(
        f"{SERVER_URL}/readings/",
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    print(
        f"Reading Sent | "
        f"T={payload['temperature']}°F "
        f"H={payload['humidity']}% "
        f"P={payload['pressure']} hPa"
    )


print("WeatherSpoke starting...")

config = {
    "enabled": True,
    "sample_interval": 300
}

last_config_refresh = 0

while True:

    try:

        now = time.time()

        if (
            now - last_config_refresh
            >= CONFIG_REFRESH_SECONDS
        ):
            config = get_config()

            print(
                "Config Updated | "
                f"enabled={config.get('enabled')} "
                f"interval={config.get('sample_interval')}"
            )

            last_config_refresh = now


        send_heartbeat()

        if not config.get("enabled", True):

            print(
                "Device disabled by controller"
            )

            time.sleep(
                config.get(
                    "sample_interval",
                    300
                )
            )

            continue

        send_reading()

        interval = config.get(
            "sample_interval",
            300
        )

        print(
            f"Sleeping {interval} seconds"
        )

        time.sleep(interval)

    except Exception as ex:

        print(
            f"ERROR: {ex}"
        )

        time.sleep(
            ERROR_RETRY_SECONDS
        )