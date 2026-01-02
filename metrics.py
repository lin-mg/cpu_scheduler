def print_metrics(processes):
    print("\nProcess  Finish  Turnaround  Waiting")

    total_waiting = 0
    total_turnaround = 0

    for p in processes:
        turnaround = p.finish_time - p.arrival_time
        waiting = turnaround - p.burst_time

        total_waiting += waiting
        total_turnaround += turnaround

        print(
            f"{p.pid:<8} {p.finish_time:<7} "
            f"{turnaround:<11} {waiting}"
        )

    n = len(processes)
    print("\nAverage Waiting Time:", total_waiting / n)
    print("Average Turnaround Time:", total_turnaround / n)
