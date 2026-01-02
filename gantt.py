def print_gantt(title, gantt):
    print(f"\n=== {title} ===")

    # 時間軸
    timeline = "Time:"
    blocks = "       "

    for t in range(len(gantt)):
        timeline += f"{t:>5}"
        blocks += f"{gantt[t]:>5}"

    timeline += f"{t+1:>5}"

    print(timeline)
    print(blocks)
