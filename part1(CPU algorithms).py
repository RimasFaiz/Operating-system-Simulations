import collections 

class ProcessInformation:
  def __init__(self, PID, Arrival_Time, Burst_Time, priority=None):
    self.PID = PID
    self.Arrival_Time = Arrival_Time
    self.Burst_Time = Burst_Time
    self.priority = priority
    self.Turn_Around_Time = 0
    self.Waiting_Time = 0
    self.remaining_burst_time = Burst_Time

  def __repr__(self):
    return f"ProcessInformation(pid={self.PID}, Arrival={self.Arrival_Time}, Burst={self.Burst_Time}, Priority={self.priority})"


def consolidate_trace(execution_trace):
    """Merge consecutive entries for the same process into single entries."""
    if not execution_trace:
        return []

    consolidated = []
    current = {
        "start_time": execution_trace[0]["start_time"],
        "pid": execution_trace[0]["pid"],
        "duration": execution_trace[0]["duration"]
    }

    for entry in execution_trace[1:]:
        end_time = current["start_time"] + current["duration"]
        if entry["pid"] == current["pid"] and entry["start_time"] == end_time:
            current["duration"] += entry["duration"]
        else:
            consolidated.append(current)
            current = {
                "start_time": entry["start_time"],
                "pid": entry["pid"],
                "duration": entry["duration"]
            }

    consolidated.append(current)
    return consolidated


def print_gantt_chart(execution_trace, title=""):
    """Print a visual Gantt chart representation of the execution trace."""
    if not execution_trace:
        print("No execution trace to display.")
        return

    consolidated = consolidate_trace(execution_trace)

    print(f"\n{'=' * 60}")
    print(f"  {title} - Gantt Chart Visualization")
    print(f"{'=' * 60}")

    process_bar = "|"
    time_markers = "0"

    for entry in consolidated:
        pid_str = f" {entry['pid']} "
        width = max(len(pid_str), entry['duration'] * 2)
        process_bar += pid_str.center(width) + "|"
        end_time = entry['start_time'] + entry['duration']
        time_markers += " " * (width) + str(end_time)

    print(process_bar)
    print(time_markers)
    print()


def print_consolidated_trace(execution_trace, title=""):
    """Print a consolidated execution trace (merged consecutive entries)."""
    if not execution_trace:
        print("No execution trace to display.")
        return

    consolidated = consolidate_trace(execution_trace)

    print(f"\n--- {title} - Consolidated Execution Trace ---")
    for entry in consolidated:
        start = entry['start_time']
        end = start + entry['duration']
        print(f"  Time {start:>3} - {end:<3}: {entry['pid']} ran for {entry['duration']} unit(s)")


def input_for_CPU_scheduling():
    processes = []
    num_processes = int(input("Please Enter the number of processes: "))

    for i in range(num_processes):
     print(f"\nEnter details for Process {i+1}: ")
     PID = input("Enter Process ID (e.g., P1): ")
     Arrival_Time = int(input("Enter Arrival time: "))
     Burst_Time = int (input("Enter Burst time: "))
     priority = int(input("Enter priority (e.g., 1): "))
     processes.append(ProcessInformation(PID,Arrival_Time,Burst_Time,priority))
    return processes

def print_scheduling_results(algorithm_title, processes_list, avg_waiting_time):
    print(f"\n##### {algorithm_title} Scheduling Algorithm #####")
    # Updated to include Priority
    print("\nProcess  | Arrival | Burst | Priority | Turn around | Wait  |")
    print("-" * 70)
    for process in processes_list:
      # Updated f-string to include process.priority
      print(f"  {process.PID:<6} | {process.Arrival_Time:<7} | {process.Burst_Time:<5} | {process.priority:<8} | {process.Turn_Around_Time:<11} | {process.Waiting_Time:<5} |")
    print("\nThe Average Waiting Time: ", avg_waiting_time)

# Helper to reset process states before each algorithm run
def reset_process_states(processes):
  for p in processes:
    p.Turn_Around_Time = 0
    p.Waiting_Time = 0
    p.remaining_burst_time = p.Burst_Time

# --- FCFS Scheduling Algorithm ---
def fcfs_scheduling(processes_to_schedule):
  n = len(processes_to_schedule)
  if n == 0:
      return [], 0, []

  fcfs_processes = sorted(processes_to_schedule, key=lambda x: x.Arrival_Time)
  execution_trace = []
  cpu_idle_until = 0

  for process in fcfs_processes:
    start_time = max(cpu_idle_until, process.Arrival_Time)
    
    if process.Arrival_Time > cpu_idle_until:
      cpu_idle_until = process.Arrival_Time

    execution_trace.append({
        "start_time": start_time,
        "pid": process.PID,
        "duration": process.Burst_Time
    })

    cpu_idle_until += process.Burst_Time
    completion_time = cpu_idle_until
    process.Turn_Around_Time = completion_time - process.Arrival_Time
    process.Waiting_Time = process.Turn_Around_Time - process.Burst_Time

  Avg_waitT_FCFS = sum(p.Waiting_Time for p in fcfs_processes) / len(fcfs_processes) if len(fcfs_processes) > 0 else 0
  return fcfs_processes, Avg_waitT_FCFS, execution_trace


# --- SJF Scheduling Algorithm (Non-Preemptive, simplified by initial sort) ---
def sjf_scheduling(processes_to_schedule):
    n = len(processes_to_schedule)
    if n == 0:
        return [], 0, []

    sjf_processes_working_copy = list(processes_to_schedule)
    sjf_processes_working_copy.sort(key=lambda x: x.Burst_Time)
    execution_trace = []
    cpu_current_time = 0

    for p in sjf_processes_working_copy:
        start_execution_time = max(cpu_current_time, p.Arrival_Time)

        execution_trace.append({
            "start_time": start_execution_time,
            "pid": p.PID,
            "duration": p.Burst_Time
        })

        p.Waiting_Time = start_execution_time - p.Arrival_Time
        cpu_current_time = start_execution_time + p.Burst_Time
        completion_time = cpu_current_time
        p.Turn_Around_Time = completion_time - p.Arrival_Time

    Avg_waitT_SJF = sum(p.Waiting_Time for p in sjf_processes_working_copy) / len(sjf_processes_working_copy) if len(sjf_processes_working_copy) > 0 else 0

    return sjf_processes_working_copy, Avg_waitT_SJF, execution_trace

# --- Non-Preemptive Priority Scheduling Algorithm (adapted from user's input) ---
def priority_scheduling_non_preemptive(processes_to_schedule):
    n = len(processes_to_schedule)
    if n == 0:
        return [], 0, []

    processes_working_copy = list(processes_to_schedule)
    execution_trace = []
    current_time = 0
    completed_count = 0
    completed_flags = [False] * n
    scheduled_processes_results = []

    while completed_count < n:
        index_to_run = -1
        highest_priority = float('inf') 

        for i in range(n):
            if not completed_flags[i] and processes_working_copy[i].Arrival_Time <= current_time:
                if processes_working_copy[i].priority < highest_priority:
                    highest_priority = processes_working_copy[i].priority
                    index_to_run = i
                elif processes_working_copy[i].priority == highest_priority:
                    if index_to_run == -1 or processes_working_copy[i].Burst_Time < processes_working_copy[index_to_run].Burst_Time:
                        index_to_run = i

        if index_to_run == -1:
            next_arrival_time = float('inf')
            for i in range(n):
                if not completed_flags[i]:
                    next_arrival_time = min(next_arrival_time, processes_working_copy[i].Arrival_Time)

            if next_arrival_time != float('inf'):
                current_time = max(current_time + 1, next_arrival_time)
            else:
                break
            continue

        p = processes_working_copy[index_to_run]
        start_execution_time = max(current_time, p.Arrival_Time)

        execution_trace.append({
            "start_time": start_execution_time,
            "pid": p.PID,
            "duration": p.Burst_Time
        })

        p.Waiting_Time = start_execution_time - p.Arrival_Time
        current_time = start_execution_time + p.Burst_Time
        completion_time = current_time
        p.Turn_Around_Time = completion_time - p.Arrival_Time

        completed_flags[index_to_run] = True
        completed_count += 1
        scheduled_processes_results.append(p)

    total_waiting_time = sum(p.Waiting_Time for p in scheduled_processes_results)
    avg_waiting_time = total_waiting_time / n if n > 0 else 0

    return scheduled_processes_results, avg_waiting_time, execution_trace

# ---Preemptive Priority Scheduling Algorithm --
def priority_scheduling_preemptive(processes_to_schedule):
    n = len(processes_to_schedule)
    if n == 0:
        return [], 0, [] #  Add an empty list for execution_trace

    working_processes = []
    for p in processes_to_schedule:
        temp_p = ProcessInformation(p.PID, p.Arrival_Time, p.Burst_Time, p.priority)
        temp_p.remaining_burst_time = p.Burst_Time
        working_processes.append(temp_p)

    current_time = 0
    completed_count = 0
    ready_queue = collections.deque() # Initialize ready_queue
    in_ready_queue = set() # Initialize in_ready_queue
    final_results_on_original_objects = []
    execution_trace = [] # Added: Initialize an empty list to store the execution trace

    while completed_count < n:
        # Add newly arrived processes to the ready queue (if not already there and not completed)
        for p in working_processes:
            if p.Arrival_Time <= current_time and p.remaining_burst_time > 0 and p.PID not in in_ready_queue:
                ready_queue.append(p)
                in_ready_queue.add(p.PID)

        # Sort the ready queue by priority (lowest number = highest priority), then arrival time, then PID
        ready_queue = collections.deque(sorted(list(ready_queue), key=lambda p: (p.priority, p.Arrival_Time, p.PID)))

        if not ready_queue:
            # If no processes are available, advance time to the next arrival or just increment
            next_arrival_time = float('inf')
            for p in working_processes:
                if p.remaining_burst_time > 0:
                    next_arrival_time = min(next_arrival_time, p.Arrival_Time)

            if next_arrival_time != float('inf'):
                current_time = max(current_time + 1, next_arrival_time)
            else: # All processes are completed
                break
            continue # Continue to the next time unit iteration

        # Select the process with the highest priority from the ready queue
        selected_process = ready_queue.popleft()
        in_ready_queue.remove(selected_process.PID)

        # Execute the selected process for one time unit
        selected_process.remaining_burst_time -= 1
        current_time += 1

        # Added: Add an entry to the execution_trace list
        execution_trace.append({
            "start_time": current_time - 1, # Start of the current time slice
            "pid": selected_process.PID,
            "duration": 1
        })

        # Check if the process has completed
        if selected_process.remaining_burst_time == 0:
            completed_count += 1
            completion_time = current_time

            # Update the metrics for the original ProcessInformation object
            original_p = next(p_orig for p_orig in processes_to_schedule if p_orig.PID == selected_process.PID)
            original_p.Turn_Around_Time = completion_time - original_p.Arrival_Time
            original_p.Waiting_Time = original_p.Turn_Around_Time - original_p.Burst_Time
            final_results_on_original_objects.append(original_p)
        else:
            # If not completed, add it back to the end of the ready queue (will be re-sorted in next iteration)
            ready_queue.append(selected_process)
            in_ready_queue.add(selected_process.PID) # Mark as in queue again

    # Sort the results by PID for consistent output
    final_results_on_original_objects.sort(key=lambda p: p.PID)

    total_waiting_time = sum(p.Waiting_Time for p in final_results_on_original_objects)
    avg_waiting_time = total_waiting_time / n if n > 0 else 0

    return final_results_on_original_objects, avg_waiting_time, execution_trace # Modified: Return the execution_trace

# --- Round Robin Scheduling Algorithm ---
def round_robin_scheduling(processes_to_schedule, time_quantum):
    n = len(processes_to_schedule)
    if n == 0:
        return [], 0, [] # Added an empty list for execution_trace

    # Create mutable copies of processes for simulation and store original burst times
    working_processes = []
    for p in processes_to_schedule:
        temp_p = ProcessInformation(p.PID, p.Arrival_Time, p.Burst_Time, p.priority)
        temp_p.remaining_burst_time = p.Burst_Time
        working_processes.append(temp_p)

    working_processes.sort(key=lambda p: p.Arrival_Time) # Sort by arrival time for initial queueing

    current_time = 0
    completed_count = 0
    ready_queue = collections.deque() # Use deque for efficient queue operations
    in_ready_queue = set() # Set to track PIDs currently in the ready_queue to prevent duplicates
    final_results_on_original_objects = [] # Stores completed original process objects with final metrics
    execution_trace = [] # Initialize an empty list to store the execution trace

    process_arrival_idx = 0 # Index to track processes not yet added to ready_queue based on arrival time

    while completed_count < n:
        # Add newly arrived processes to the ready queue
        while process_arrival_idx < n and \
              working_processes[process_arrival_idx].Arrival_Time <= current_time:
            p = working_processes[process_arrival_idx]
            if p.PID not in in_ready_queue and p.remaining_burst_time > 0:
                ready_queue.append(p)
                in_ready_queue.add(p.PID)
            process_arrival_idx += 1

        if not ready_queue:
            # If CPU is idle, advance time to the next process arrival
            if process_arrival_idx < n:
                current_time = max(current_time, working_processes[process_arrival_idx].Arrival_Time)
                continue # Re-evaluate for new arrivals at this new time
            else:
                # All processes have arrived and ready_queue is empty, implies all completed
                break

        process_to_run = ready_queue.popleft()
        in_ready_queue.remove(process_to_run.PID)

        # Determine actual execution duration (min of time quantum and remaining burst time)
        execution_duration = min(time_quantum, process_to_run.remaining_burst_time)

        # Capture execution trace *before* updating current_time
        execution_trace.append({
            "start_time": current_time,
            "pid": process_to_run.PID,
            "duration": execution_duration
        })

        # Execute the process for the determined duration
        process_to_run.remaining_burst_time -= execution_duration
        current_time += execution_duration

        # Add any processes that arrive *during* this execution slice to the ready queue
        while process_arrival_idx < n and \
              working_processes[process_arrival_idx].Arrival_Time <= current_time:
            p = working_processes[process_arrival_idx]
            if p.PID not in in_ready_queue and p.remaining_burst_time > 0:
                ready_queue.append(p)
                in_ready_queue.add(p.PID)
            process_arrival_idx += 1

        # Check if the process has completed
        if process_to_run.remaining_burst_time == 0:
            completed_count += 1
            completion_time = current_time

            # Update the metrics for the original ProcessInformation object
            original_p = next(p_orig for p_orig in processes_to_schedule if p_orig.PID == process_to_run.PID)
            original_p.Turn_Around_Time = completion_time - original_p.Arrival_Time
            original_p.Waiting_Time = original_p.Turn_Around_Time - original_p.Burst_Time
            final_results_on_original_objects.append(original_p)
        else:
            # If not completed, add it back to the end of the ready queue
            ready_queue.append(process_to_run)
            in_ready_queue.add(process_to_run.PID) # Mark as in queue again

    final_results_on_original_objects.sort(key=lambda p: p.PID) # Sort by PID for consistent output
    total_waiting_time = sum(p.Waiting_Time for p in final_results_on_original_objects)
    avg_waiting_time = total_waiting_time / n if n > 0 else 0

    return final_results_on_original_objects, avg_waiting_time, execution_trace # Return the execution_trace


def main():
  #Main execution flow
  all_input_processes = input_for_CPU_scheduling()

  #FCFS Scheduling Algorithm
  reset_process_states(all_input_processes)
  fcfs_processes, avg_wt_fcfs, fcfs_execution_trace = fcfs_scheduling(all_input_processes)
  print_gantt_chart(fcfs_execution_trace, "FCFS")
  print_consolidated_trace(fcfs_execution_trace, "FCFS")
  print_scheduling_results("FCFS", fcfs_processes, avg_wt_fcfs)

  #SJF Scheduling Algorithm (Non-Preemptive)
  reset_process_states(all_input_processes)
  sjf_processes, avg_wt_sjf, sjf_execution_trace = sjf_scheduling(all_input_processes)
  print_gantt_chart(sjf_execution_trace, "SJF (Simplified)")
  print_consolidated_trace(sjf_execution_trace, "SJF (Simplified)")
  print_scheduling_results("SJF (Simplified)", sjf_processes, avg_wt_sjf)

  #Execution of Non-Preemptive Priority Scheduling
  reset_process_states(all_input_processes)
  priority_processes_np, avg_wt_priority_np, np_execution_trace = priority_scheduling_non_preemptive(all_input_processes)
  print_gantt_chart(np_execution_trace, "Priority (Non-Preemptive)")
  print_consolidated_trace(np_execution_trace, "Priority (Non-Preemptive)")
  print_scheduling_results("Priority (Non-Preemptive)", priority_processes_np, avg_wt_priority_np)

  #Execution of Preemptive Priority Scheduling
  reset_process_states(all_input_processes)
  priority_processes_p, avg_wt_priority_p, pp_execution_trace = priority_scheduling_preemptive(all_input_processes)
  print_gantt_chart(pp_execution_trace, "Priority (Preemptive)")
  print_consolidated_trace(pp_execution_trace, "Priority (Preemptive)")
  print_scheduling_results("Priority (Preemptive)", priority_processes_p, avg_wt_priority_p)

  #Execution of Round Robin Scheduling
  reset_process_states(all_input_processes)
  time_quantum = int(input("\nEnter Time Quantum for Round Robin: "))
  rr_processes, avg_wt_rr, rr_execution_trace = round_robin_scheduling(all_input_processes, time_quantum)
  print_gantt_chart(rr_execution_trace, "Round Robin")
  print_consolidated_trace(rr_execution_trace, "Round Robin")
  print_scheduling_results("Round Robin", rr_processes, avg_wt_rr)

if __name__ == '__main__':
  main()