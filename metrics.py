def print_metrics(processes):
    # 印出每個 process 的 Turnaround 與 Waiting Time
    print("\nProcess  Turnaround  Waiting")

    total_waiting = 0
    total_turnaround = 0

    for p in processes:
        # Turnaround = 完成時間 - 到達時間
        turnaround = p.finish_time - p.arrival_time

        # Waiting = Turnaround - 實際執行時間
        waiting = turnaround - p.burst_time

        total_waiting += waiting
        total_turnaround += turnaround

        # 每個 process 的結果
        print(
            f"{p.pid:<8} "
            f"{turnaround:<11} {waiting}"
        )

    n = len(processes)

    # 平均等待與平均周轉時間
    print("\nAverage Waiting Time:", total_waiting / n)
    print("Average Turnaround Time:", total_turnaround / n)
