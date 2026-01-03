def print_gantt(title, gantt):
    # 印出該排程演算法的 Gantt Chart
    print(f"\n=== {title} ===")

    # 上排：時間軸，下排：執行中的 process
    timeline = "Time:"
    blocks = "       "

    for t in range(len(gantt)):
        # 每個時間單位對應一格
        timeline += f"{t:>5}"
        blocks += f"{gantt[t]:>5}"

    # 補上最後的結束時間
    timeline += f"{t+1:>5}"

    print(timeline)
    print(blocks)
