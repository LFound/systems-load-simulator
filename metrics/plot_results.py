import csv
import matplotlib.pyplot as plt


workers = []
avg_latencies = []
throughputs = []

with open("results_summary.csv", "r") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        workers.append(int(row["workers"]))
        avg_latencies.append(float(row["average_latency"]))
        throughputs.append(float(row["throughput"]))

plt.figure()
plt.bar(workers, avg_latencies)
plt.xlabel("Number of Workers")
plt.ylabel("Average Latency")
plt.title("Average Latency vs Worker Count")
plt.xticks(workers)
plt.tight_layout()
plt.savefig("average_latency.png")
plt.show()

plt.figure()
plt.bar(workers, throughputs)
plt.xlabel("Number of Workers")
plt.ylabel("Throughput (jobs/unit time)")
plt.title("Throughput vs Worker Count")
plt.xticks(workers)
plt.tight_layout()
plt.savefig("throughput.png")
plt.show()