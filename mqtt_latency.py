import paho.mqtt.client as mqtt
import time
import csv


# MQTT Configuration
BROKER = "1e1002fc03794c068156c38e97f53e12.s1.eu.hivemq.cloud" #HiveMQ server
PORT = 8883 #port
USERNAME = "ananas1234" #mqtt username
PASSWORD = "Password1234" #mqtt password

TOPIC_CMD = "voice"
TOPIC_ECHO = "voice/commands"

# Scenario configurations
SCENARIOS = {
    "C": {"messages": 10, "delay": 0.05, "csv": "latency_C.csv"}, #Change delay to 0.5 for normal scenario. Note the filename
    "D": {"messages": 100, "delay": 0.05, "csv": "latency_D.csv"}, #Change delay to 0.5 for normal scenario. Note the filename
}


# Function to run a scenario
def run_scenario(name, messages, delay, csv_filename):
    print(f"\nRunning Scenario {name}: {messages} messages, delay {delay}s")

    csv_file = open(csv_filename, "w", newline="")
    csv_writer = csv.writer(csv_file)
    csv_writer.writerow(["timestamp_sent", "led_state", "latency_ms"])


    # Callback for echoes
    def on_message(client, userdata, msg):
        payload = msg.payload.decode()
        try:
            ts_str, cmd = payload.split(",")  # timestamp first, then cmd
            ts_sent = int(ts_str)
            latency = int(time.time() * 1000) - ts_sent
            print(f"Echo received: {payload}, Latency: {latency} ms")
            csv_writer.writerow([ts_sent, cmd, latency])
            csv_file.flush()
        except Exception as e:
            print("Invalid payload:", payload, e)

    
    # MQTT client setup
    client = mqtt.Client()
    client.username_pw_set(USERNAME, PASSWORD)
    client.on_message = on_message
    client.tls_set()
    client.connect(BROKER, PORT)
    client.subscribe(TOPIC_ECHO)
    client.loop_start()
    
    time.sleep(1)  # ensure subscription is active


    # Publish messages
    for i in range(messages):
        ts = int(time.time() * 1000)
        cmd = "on" if i % 2 == 0 else "off"
        payload = f"{ts},{cmd}"  
        print(f"Publishing: {payload}")
        client.publish(TOPIC_CMD, payload)
        time.sleep(delay)

    # Wait a little to receive last echoes
    time.sleep(3)
    client.loop_stop()
    csv_file.close()
    print(f"Scenario {name} complete. CSV saved as {csv_filename}")


# Run both scenarios
for scenario, cfg in SCENARIOS.items():
    run_scenario(scenario, cfg["messages"], cfg["delay"], cfg["csv"])

print("\nAll scenarios completed.")
