# sum_mpi.py
from mpi4py import MPI
import numpy as np

#componets used MPI.COMM_WORLD: Default communicator (all processes)

#comm.Get_rank(): Gets the current process ID

#comm.Get_size(): Gets the total number of processes

#Scatter: Sends chunks of data to all processes

#Gather: Collects data from all processes to root

#Setup MPI
def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
# Define and Distribute the Array

    N = 16  # Total number of elements
    chunk_size = N // size #how may elements will each process will handle

    # Initialize array at root (rank 0)
    if rank == 0:
        array = np.arange(1, N+1, dtype=np.int32)  # Values 1..16
        print("="*50)
        print(f"MASTER PROCESS (Rank 0): Initial array = {array}")
        print("="*50)
    else:
        array = None

    # Scatter chunks to all processes
    local_array = np.empty(chunk_size, dtype=np.int32)
    comm.Scatter(array, local_array, root=0)

    # Each process prints its received data
    print(f"PROCESS {rank}: Received data = {local_array}")

    # Calculate local sum with 64‑bit to match MPI_LONG_LONG
    local_sum = np.sum(local_array, dtype=np.int64)
    print(f"PROCESS {rank}: Calculated partial sum = {local_sum}\n")

    # Gather all partial sums at root
    partial_sums = None
    if rank == 0:
        partial_sums = np.empty(size, dtype=np.int64)
    comm.Gather(local_sum, partial_sums, root=0)

    # Root calculates final sum
    if rank == 0:
        print("\n" + "="*50)
        print("SUMMARIZING RESULTS FROM ALL PROCESSORS:")
        print("="*50)
        for i, ps in enumerate(partial_sums):
            print(f"Processor {i} returned partial sum: {ps}")
        total_sum = np.sum(partial_sums, dtype=np.int64)
        print("\n" + "="*50)
        print(f"FINAL SUM CALCULATED = {total_sum}")
        print("="*50)

if __name__ == "__main__":
    main()
