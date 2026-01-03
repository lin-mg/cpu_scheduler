def fcfs(processes):
    time = 0
    ready_queue = []
    gantt = []

    # 依 arrival_time 排序
    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    while finished < n:
        # 1. 將已到達的 process 加入 ready_queue
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. 如果 CPU 有 process 可跑
        if ready_queue:
            # FCFS：永遠選最前面
            current = ready_queue[0]

            if current.start_time is None:
                current.start_time = time

            # 跑 1 個時間單位
            current.remaining_time -= 1
            gantt.append(current.pid)

            # 跑完就移出
            if current.remaining_time == 0:
                current.finish_time = time + 1
                ready_queue.pop(0)
                finished += 1
        else:
            gantt.append("Idle")

        time += 1

    return gantt

def sjf(processes):
    time = 0
    ready_queue = []
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    # 現在正在執行的 process
    current = None

    while finished < n:
        # 1. 將已到達的 process 加入 ready_queue
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. 只有 CPU 空閒時，才選新的 process
        if current is None and ready_queue:
            ready_queue.sort(key=lambda p: p.burst_time)
            current = ready_queue.pop(0)

            if current.start_time is None:
                current.start_time = time

        # 3. 執行 current
        if current:
            current.remaining_time -= 1
            gantt.append(current.pid)

            if current.remaining_time == 0:
                current.finish_time = time + 1
                finished += 1

                # CPU 釋放
                current = None
        else:
            gantt.append("Idle")

        time += 1

    return gantt

def srjf(processes):
    time = 0
    ready_queue = []
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    while finished < n:
        # 1. 將已到達的 process 加入 ready_queue
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. 每個時間單位都重新選 remaining_time 最短的
        if ready_queue:
            ready_queue.sort(key=lambda p: p.remaining_time)
            current = ready_queue[0]

            if current.start_time is None:
                current.start_time = time

            current.remaining_time -= 1
            gantt.append(current.pid)

            if current.remaining_time == 0:
                current.finish_time = time + 1
                ready_queue.remove(current)
                finished += 1
        else:
            gantt.append("Idle")

        time += 1

    return gantt

def priority_nonpreemptive(processes):
    time = 0
    ready_queue = []
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    # 現在正在執行的 process
    current = None

    while finished < n:
        # 1. 加入已到達的 process
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. CPU 空閒才選新的
        if current is None and ready_queue:
            ready_queue.sort(key=lambda p: p.priority)
            current = ready_queue.pop(0)

            if current.start_time is None:
                current.start_time = time

        # 3. 執行
        if current:
            current.remaining_time -= 1
            gantt.append(current.pid)

            if current.remaining_time == 0:
                current.finish_time = time + 1
                finished += 1
                current = None
        else:
            gantt.append("Idle")

        time += 1

    return gantt

def priority_preemptive(processes):
    time = 0
    ready_queue = []
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    while finished < n:
        # 1. 加入已到達的 process
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. 每個時間單位重新選 priority 最小的
        if ready_queue:
            ready_queue.sort(key=lambda p: p.priority)
            current = ready_queue[0]

            if current.start_time is None:
                current.start_time = time

            current.remaining_time -= 1
            gantt.append(current.pid)

            if current.remaining_time == 0:
                current.finish_time = time + 1
                ready_queue.remove(current)
                finished += 1
        else:
            gantt.append("Idle")

        time += 1

    return gantt

def rr(processes, quantum):
    time = 0
    ready_queue = []
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)

    # 指向下一個尚未加入 ready_queue 的 process
    index = 0

    while finished < n:
        # 1. 若 ready_queue 為空，時間跳到下一個 arrival
        if not ready_queue and index < n:
            time = max(time, processes[index].arrival_time)

        # 2. 加入所有 arrival_time <= time 的 process
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        if not ready_queue:
            continue

        current = ready_queue.pop(0)

        if current.start_time is None:
            current.start_time = time

        run_time = min(quantum, current.remaining_time)

        # 一次跑完整個 quantum
        for _ in range(run_time):
            gantt.append(current.pid)
            time += 1

            # quantum 中途 arrival 直接進 queue
            while index < n and processes[index].arrival_time <= time:
                ready_queue.append(processes[index])
                index += 1

        current.remaining_time -= run_time

        if current.remaining_time == 0:
            current.finish_time = time
            finished += 1
        else:
            # quantum 用完才丟回 queue
            ready_queue.append(current)

    return gantt
