class Process:
    def __init__(self, pid, arrival_time, burst_time, priority):
        self.pid = pid                          # Process ID，例如 "P1"
        self.arrival_time = arrival_time        # 到達時間
        self.burst_time = burst_time            # CPU burst time
        self.remaining_time = burst_time        # 剩餘執行時間
        self.priority = priority                # Priority（數字越小代表越高）

        # 執行狀態紀錄
        self.start_time = None                  # 第一次被執行的時間
        self.finish_time = None                 # 完成時間
