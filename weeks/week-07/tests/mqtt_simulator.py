#!/usr/bin/env python3
"""
MQTT sensor simulator — publishes fake sensor readings for Week 7 lab testing.

Usage:
  python tests/mqtt_simulator.py
  python tests/mqtt_simulator.py --broker localhost --count 100 --interval 0.5

Topic schema: sensors/{device_id}/{metric}
"""
import argparse
import json
import random
import time
import paho.mqtt.client as mqtt


DEVICES = ["esp32-01", "esp32-02", "rpi-01"]
METRICS = {
    "temperature": lambda: round(random.uniform(18.0, 40.0), 2),
    "humidity":    lambda: round(random.uniform(20.0, 90.0), 2),
    "motion":      lambda: random.choice([0, 1]),
    "light":       lambda: round(random.uniform(0.0, 1000.0), 1),
}


def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print(f"Connected to broker")
    else:
        print(f"Connection failed: rc={rc}")


def simulate(broker: str, port: int, count: int, interval: float):
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.connect(broker, port, keepalive=60)
    client.loop_start()

    sent = 0
    try:
        while count == 0 or sent < count:
            device = random.choice(DEVICES)
            metric = random.choice(list(METRICS.keys()))
            value = METRICS[metric]()
            topic = f"sensors/{device}/{metric}"
            payload = json.dumps({
                "device_id": device,
                "metric": metric,
                "value": value,
                "ts": time.time(),
            })
            result = client.publish(topic, payload, qos=1)
            print(f"  → {topic}: {value}")
            sent += 1
            time.sleep(interval)
    except KeyboardInterrupt:
        print(f"\nStopped after {sent} messages.")
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="MQTT IoT sensor simulator")
    p.add_argument("--broker", default="localhost")
    p.add_argument("--port", type=int, default=1883)
    p.add_argument("--count", type=int, default=50, help="0 = run forever")
    p.add_argument("--interval", type=float, default=0.5, help="seconds between messages")
    args = p.parse_args()
    simulate(args.broker, args.port, args.count, args.interval)
