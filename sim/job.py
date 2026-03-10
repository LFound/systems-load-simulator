class Job:
    def __init__(self, job_id, duration, arrival_time):
        self.job_id = job_id
        self.duration = duration
        self.arrival_time = arrival_time
        self.finish_time = None