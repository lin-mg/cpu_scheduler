from process import Process
from schedulers import *
from simulator import run_scheduler

def input_processes(n):
    processes = []

    print(f"請輸入 {n} 個 process 的資訊：")

    for i in range(n):
        print(f"\nProcess {i+1}:")
        pid = input("PID: ")
        arrival = int(input("Arrival Time: "))
        burst = int(input("Burst Time: "))
        priority = int(input("Priority: "))

        processes.append(Process(pid, arrival, burst, priority))

    return processes


def input_quantum():
    return int(input("\n請輸入 Round Robin 的 Time Quantum: "))


if __name__ == "__main__":
    processes = input_processes(5)
    quantum = input_quantum()

    # ⚠ 每次跑一個演算法，都要複製 process（避免狀態殘留）
    def clone(ps):
        return [Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in ps]

    run_scheduler("FCFS", fcfs, clone(processes))
    run_scheduler("SJF", sjf, clone(processes))
    run_scheduler("SRJF", srjf, clone(processes))
    run_scheduler("Priority (Non-preemptive)", priority_nonpreemptive, clone(processes))
    run_scheduler("Priority (Preemptive)", priority_preemptive, clone(processes))
    run_scheduler(f"Round Robin (q={quantum})", rr, clone(processes), quantum)

