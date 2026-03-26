import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class Bankers_Algorithm:
    def __init__(self, available, max_matrix, allocation):
        self.available = np.array(available)
        self.max_matrix = np.array(max_matrix)
        self.allocation = np.array(allocation)
        self.need = self.max_matrix - self.allocation
        self.n_processes = self.max_matrix.shape[0]
        self.n_resources = self.max_matrix.shape[1]

    def display_table(self):
        df_max = pd.DataFrame(self.max_matrix, columns=[f"R{i}" for i in range(self.n_resources)])
        df_alloc = pd.DataFrame(self.allocation, columns=[f"R{i}" for i in range(self.n_resources)])
        df_need = pd.DataFrame(self.need, columns=[f"R{i}" for i in range(self.n_resources)])

        print("\n--- MAX MATRIX ---\n", df_max)
        print("\n--- ALLOCATION MATRIX ---\n", df_alloc)
        print("\n--- NEED MATRIX ---\n", df_need)
        print("\n--- AVAILABLE RESOURCES ---\n",
              dict(zip([f"R{i}" for i in range(self.n_resources)], self.available)))

    def plot_available(self):
        plt.figure(figsize=(5, 3))
        plt.bar([f"R{i}" for i in range(self.n_resources)], self.available)
        plt.title("Available Resources After Update")
        plt.xlabel("Resources")
        plt.ylabel("Units Available")
        plt.tight_layout()
        plt.show()

    def is_safe_state(self):
        work = self.available.copy()
        finish = [False] * self.n_processes
        safe_sequence = []

        
        count = 0
        while count < self.n_processes:
            found = False
            for p in range(self.n_processes):
                if not finish[p] and all(self.need[p] <= work):
                    work += self.allocation[p]
                    finish[p] = True
                    safe_sequence.append(p)
                    found = True
                    count += 1
            if not found:
                break # No process can be executed

        return all(finish), safe_sequence

    def request_resources(self, pid, request):
        request = np.array(request)

        if any(request > self.need[pid]):
            return False, "ERROR: Request exceeds maximum claim."

        if any(request > self.available):
            return False, "Request exceeds available resources; process must wait."
        self.available -= request
        self.allocation[pid] += request
        self.need[pid] -= request

        safe, seq = self.is_safe_state()
        if safe:
            return True, f"Request granted. Safe sequence: {['P'+str(x) for x in seq]}"
        else:
            self.available += request
            self.allocation[pid] -= request
            self.need[pid] += request
            return False, "Request would lead to unsafe state. Denied."


def main():
    print("==  BANKER’S ALGORITHM  ==")
    print("Please Enter Values With Space Separated Numbers ")

    n = int(input("The Number of processes: "))
    m = int(input("The Number of resources: "))

    available = list(map(int, input("Available: ").split()))
    max_matrix = [list(map(int, input(f"Max P{i}: ").split())) for i in range(n)]
    allocation = [list(map(int, input(f"Allocation P{i}: ").split())) for i in range(n)]

    banker = Bankers_Algorithm(available, max_matrix, allocation)

    banker.display_table()
    banker.plot_available()

    safe, seq = banker.is_safe_state()

    print("\nSAFE STATE:" if safe else "\nUNSAFE STATE:")
    if safe:
        print("The Safe Sequence:", " -> ".join("P" + str(x) for x in seq))

    while True:
        pid = int(input("\nProcess Making Request: "))
        request = list(map(int, input("Request Vector: ").split()))
        granted, message = banker.request_resources(pid, request)
        print(message)

        banker.display_table()
        banker.plot_available()

        if input("Any other requests? (y or n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()
