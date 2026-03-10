import os
import matplotlib.pyplot as plt
from sim.engine import Simulation

if __name__ == "__main__":
    # Ensure results folder exists
    os.makedirs("results", exist_ok=True)

    policies = ["fifo", "sjf"]
    all_results = []

    for policy in policies:
        print(f"\n--- Running simulation with policy={policy} ---")
        sim = Simulation(
            num_workers=2,
            total_jobs=100,
            arrival_chance=0.95,
            seed=42,
            queue_policy=policy
        )
        results = sim.run()
        results["policy"] = policy
        all_results.append(results)

    print("\nSummary")
    print("Policy | Total Time | Max Queue | Avg Latency | Max Latency | Throughput")
    print("-" * 76)

    for result in all_results:
        print(
            f"{result['policy']:>6} | "
            f"{result['total_simulated_time']:>10} | "
            f"{result['max_queue_depth']:>9} | "
            f"{result['average_latency']:>11.2f} | "
            f"{result['max_latency']:>11} | "
            f"{result['throughput']:>10.2f}"
        )

    policy_labels = [result["policy"] for result in all_results]
    avg_latencies = [result["average_latency"] for result in all_results]
    max_latencies = [result["max_latency"] for result in all_results]

    plt.figure()
    plt.bar(policy_labels, avg_latencies)
    plt.xlabel("Queue Policy")
    plt.ylabel("Average Latency")
    plt.title("Average Latency by Scheduling Policy")
    plt.tight_layout()
    plt.savefig("results/policy_avg_latency.png")
    plt.close()

    plt.figure()
    plt.bar(policy_labels, max_latencies)
    plt.xlabel("Queue Policy")
    plt.ylabel("Max Latency")
    plt.title("Max Latency by Scheduling Policy")
    plt.tight_layout()
    plt.savefig("results/policy_max_latency.png")
    plt.close()

    print("\nSaved plots:")
    print("- results/policy_avg_latency.png")
    print("- results/policy_max_latency.png")