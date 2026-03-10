from collections import deque


class JobQueue:
    def __init__(self, policy="fifo"):
        self.policy = policy
        self.queue = deque()

    def add_job(self, job):
        self.queue.append(job)

    def get_job(self):
        if not self.queue:
            return None

        if self.policy == "fifo":
            return self.queue.popleft()

        if self.policy == "sjf":
            shortest_job = min(self.queue, key=lambda job: job.duration)
            self.queue.remove(shortest_job)
            return shortest_job

        raise ValueError(f"Unknown queue policy: {self.policy}")

    def size(self):
        return len(self.queue)