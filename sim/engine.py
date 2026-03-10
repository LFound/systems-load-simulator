import random
from sim.job import Job
from sim.queue import JobQueue
from sim.workers import WorkerPool


class Simulation:
    def __init__(self, num_workers=2, total_jobs=50, arrival_chance=0.3, seed=None, queue_policy="fifo"):
        self.queue = JobQueue(policy=queue_policy)
        self.workers = WorkerPool(num_workers)

        self.num_workers = num_workers
        self.total_jobs = total_jobs
        self.arrival_chance = arrival_chance
        self.seed = seed
        self.queue_policy = queue_policy

        if self.seed is not None:
            random.seed(self.seed)

        self.created = 0
        self.completed = 0
        self.current_time = 0

        self.max_queue_size = 0
        self.completed_jobs = []
        self.queue_history = []

    def maybe_generate_job(self):
        if self.created < self.total_jobs and random.random() < self.arrival_chance:
            duration = random.randint(1, 5)
            job = Job(
                job_id=self.created,
                duration=duration,
                arrival_time=self.current_time,
            )
            self.queue.add_job(job)
            self.created += 1

    def assign_jobs(self):
        while self.workers.available():
            job = self.queue.get_job()
            if job is None:
                break
            self.workers.assign_job(job, self.current_time)

    def complete_jobs(self):
        completed_jobs = self.workers.release_completed(self.current_time)
        self.completed += len(completed_jobs)
        self.completed_jobs.extend(completed_jobs)

    def print_latency_stats(self):
        latencies = [
            job.finish_time - job.arrival_time
            for job in self.completed_jobs
        ]

        avg_latency = sum(latencies) / len(latencies)
        max_latency = max(latencies)

        print(f"Average latency: {avg_latency:.2f}")
        print(f"Max latency: {max_latency}")

    def run(self):
        while self.completed < self.total_jobs:
            self.maybe_generate_job()
            self.complete_jobs()
            self.assign_jobs()

            self.max_queue_size = max(self.max_queue_size, self.queue.size())
            self.queue_history.append((self.current_time, self.queue.size()))
            self.current_time += 1

        latencies = [
            job.finish_time - job.arrival_time
            for job in self.completed_jobs
        ]

        avg_latency = sum(latencies) / len(latencies)
        max_latency = max(latencies)
        throughput = self.completed / self.current_time

        results = {
            "jobs_created": self.created,
            "jobs_processed": self.completed,
            "max_queue_depth": self.max_queue_size,
            "total_simulated_time": self.current_time,
            "average_latency": avg_latency,
            "max_latency": max_latency,
            "throughput": throughput,
            "queue_history": self.queue_history,
        }

        print("Simulation complete")
        print(f"Jobs created: {results['jobs_created']}")
        print(f"Jobs processed: {results['jobs_processed']}")
        print(f"Max queue depth: {results['max_queue_depth']}")
        print(f"Total simulated time: {results['total_simulated_time']}")
        print(f"Average latency: {results['average_latency']:.2f}")
        print(f"Max latency: {results['max_latency']}")
        print(f"Throughput: {results['throughput']:.2f} jobs/unit time")

        return results