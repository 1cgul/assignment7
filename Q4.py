import threading
import time

# Two mutex locks representing the two forks
fork0 = threading.Lock()
fork1 = threading.Lock()

def philosopher(phil_id):
    """Each philosopher thinks and eats 3 times"""
    for i in range(3):
        # Thinking
        print(f"Philosopher {phil_id} is thinking...")
        time.sleep(0.5)
        
        # Deadlock avoidance: Phil 0 picks forks in order 0->1, Phil 1 picks in order 0->1 too
        # This breaks the circular wait condition
        if phil_id == 0:
            # Phil 0: pick fork 0 first, then fork 1
            fork0.acquire()
            print(f"Philosopher {phil_id} picked up fork 0")
            fork1.acquire()
            print(f"Philosopher {phil_id} picked up fork 1")
        else:
            # Phil 1: also pick fork 0 first, then fork 1 (same order prevents deadlock)
            fork0.acquire()
            print(f"Philosopher {phil_id} picked up fork 0")
            fork1.acquire()
            print(f"Philosopher {phil_id} picked up fork 1")
        
        # Eating
        print(f"Philosopher {phil_id} is EATING")
        time.sleep(0.5)
        
        # Put down forks
        fork1.release()
        print(f"Philosopher {phil_id} put down fork 1")
        fork0.release()
        print(f"Philosopher {phil_id} put down fork 0")
    
    print(f"Philosopher {phil_id} is done")

# Create threads for both philosophers
phil0_thread = threading.Thread(target=philosopher, args=(0,))
phil1_thread = threading.Thread(target=philosopher, args=(1,))

# Start both philosophers
print("Starting dining philosophers simulation...")
phil0_thread.start()
phil1_thread.start()

# Wait for both to finish
phil0_thread.join()
phil1_thread.join()

print("\nSimulation complete - no deadlock occurred")

