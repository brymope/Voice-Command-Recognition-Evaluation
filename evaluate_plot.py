import csv
import matplotlib.pyplot as plt

# Function to read CSV and return lists
def read_latency_csv(filename):
    timestamps = []
    states = []
    latencies = []
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            timestamps.append(int(row['timestamp_sent']))
            states.append(row['led_state'])
            latencies.append(float(row['latency_ms']))
    return timestamps, states, latencies

# Function to plot latency with color-coded states
def plot_latency(timestamps, states, latencies, title):
    plt.figure(figsize=(10, 5))
    
    on_indices = [i+1 for i, s in enumerate(states) if s.lower() == 'on']
    off_indices = [i+1 for i, s in enumerate(states) if s.lower() == 'off']
    on_latencies = [lat for i, lat in enumerate(latencies) if states[i].lower() == 'on']
    off_latencies = [lat for i, lat in enumerate(latencies) if states[i].lower() == 'off']
    
    plt.plot(on_indices, on_latencies, 'o-', color='green', label='LED ON')
    plt.plot(off_indices, off_latencies, 'o-', color='red', label='LED OFF')
    
    plt.title(title)
    plt.xlabel('Message Index')
    plt.ylabel('Latency (ms)')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Read CSV files
timestamps_A, states_A, latencies_A = read_latency_csv('latency_A.csv')  #Change filename as to Latency_C.csv for scenario C
timestamps_B, states_B, latencies_B = read_latency_csv('latency_B.csv')  #Change filename as to Latency_D.csv for scenario D


# Individual plots
plot_latency(timestamps_A, states_A, latencies_A, 'MQTT Requests – Small number of message (10 messages) for every 0.05s')
plot_latency(timestamps_B, states_B, latencies_B, 'MQTT Requests – Large no of message (100 messages) for every 0.05s')

# Combined plot for comparison
plt.figure(figsize=(12, 6))

# Scenario A
on_indices_A = [i+1 for i, s in enumerate(states_A) if s.lower() == 'on']
off_indices_A = [i+1 for i, s in enumerate(states_A) if s.lower() == 'off']
on_latencies_A = [lat for i, lat in enumerate(latencies_A) if states_A[i].lower() == 'on']
off_latencies_A = [lat for i, lat in enumerate(latencies_A) if states_A[i].lower() == 'off']

plt.plot(on_indices_A, on_latencies_A, 'o-', color='green', label='LED ON')
plt.plot(off_indices_A, off_latencies_A, 'o-', color='lime', label='LED OFF')

# Scenario B
on_indices_B = [i+1 for i, s in enumerate(states_B) if s.lower() == 'on']
off_indices_B = [i+1 for i, s in enumerate(states_B) if s.lower() == 'off']
on_latencies_B = [lat for i, lat in enumerate(latencies_B) if states_B[i].lower() == 'on']
off_latencies_B = [lat for i, lat in enumerate(latencies_B) if states_B[i].lower() == 'off']

plt.plot(on_indices_B, on_latencies_B, 'x--', color='red', label='LED ON')
plt.plot(off_indices_B, off_latencies_B, 'x--', color='orange', label='LED OFF')

plt.title('Combined Latency Comparison – Normal vs Stress')
plt.xlabel('Message Index')
plt.ylabel('Latency (ms)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
