
import heapq


def run_scheduler(jobs):
    priority_queue = []

    for job_name, priority in jobs:
        heapq.heappush(priority_queue, (priority, job_name))

    release_order = []

    while priority_queue:
        priority, job_name = heapq.heappop(priority_queue)
        release_order.append(job_name)
        print("Released:", job_name, "| Priority:", priority)

    return release_order


if __name__ == "__main__":
    jobs = [
        ("Job A", 3),
        ("Job B", 1),
        ("Job C", 5),
        ("Job D", 2),
        ("Job E", 1)
    ]

    print("Jobs are released from highest to lowest priority:")
    order = run_scheduler(jobs)
    print("Release order:", order)
