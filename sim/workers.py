class WorkerPool:
    def __init__(self, num_workers):
        self.num_workers = num_workers
        self.busy_workers = []

    def available(self):
        return len(self.busy_workers) < self.num_workers

    def assign_job(self, job, current_time):
        finish_time = current_time + job.duration
        self.busy_workers.append((job, finish_time))

    def release_completed(self, current_time):
        completed_jobs = []
        still_busy = []

        for job, finish_time in self.busy_workers:
            if current_time >= finish_time:
                job.finish_time = finish_time
                completed_jobs.append(job)
            else:
                still_busy.append((job, finish_time))

        self.busy_workers = still_busy
        return completed_jobs