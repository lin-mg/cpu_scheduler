from gantt import print_gantt
from metrics import print_metrics

def run_scheduler(title, scheduler, processes, *args):
    gantt = scheduler(processes, *args)
    print_gantt(title, gantt)
    print_metrics(processes)
