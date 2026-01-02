def fcfs(processes):
    time = 0
    ready_queue = []
    gantt = []

    # 依 arrival_time 排序（FCFS 核心）
    processes = sorted(processes, key=lambda p: p.arrival_time)

    finished = 0
    n = len(processes)
    index = 0   # 指向下一個尚未加入 ready_queue 的 process

    while finished < n:
        # 1. 將已到達的 process 加入 ready_queue
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        # 2. 如果 CPU 有 process 可跑
        if ready_queue:
            current = ready_queue[0]  # FCFS：永遠選最前面

            if current.start_time is None:
                current.start_time = time

            # 執行 1 個時間單位
            current.remaining_time -= 1
            gantt.append(current.pid)

            # 若執行完畢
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
    index = 0
    current = None   # 🔑 現在正在執行的 process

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
                current = None   # 🔑 CPU 釋放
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
    index = 0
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
    gantt = []

    processes = sorted(processes, key=lambda p: p.arrival_time)
    ready_queue = []

    index = 0
    finished = 0
    n = len(processes)

    while finished < n:
        # 若 ready_queue 為空，時間跳到下一個 arrival
        if not ready_queue and index < n:
            time = max(time, processes[index].arrival_time)

        # 加入所有 arrival_time <= time 的 process
        while index < n and processes[index].arrival_time <= time:
            ready_queue.append(processes[index])
            index += 1

        if not ready_queue:
            continue

        current = ready_queue.pop(0)

        if current.start_time is None:
            current.start_time = time

        run_time = min(quantum, current.remaining_time)

        # 執行整個 chunk
        for _ in range(run_time):
            gantt.append(current.pid)
            time += 1

            # ⚠️ 關鍵：chunk 執行中 arrival 立刻進 queue
            while index < n and processes[index].arrival_time <= time:
                ready_queue.append(processes[index])
                index += 1

        current.remaining_time -= run_time

        if current.remaining_time == 0:
            current.finish_time = time
            finished += 1
        else:
            # chunk 跑完，**一定最後才丟回 queue**
            ready_queue.append(current)

    return gantt
