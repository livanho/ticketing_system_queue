import queue
import random
import time
from datetime import datetime


class Ticket:
    """Represents a ticket in the ticketing system."""
    
    def __init__(self, ticket_number):
        self.ticket_number = ticket_number
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self):
        return f"Ticket #{self.ticket_number} (Generated: {self.timestamp})"


def generate_tickets(num_tickets=5, ticket_queue=None):
    """
    Simulate the arrival of customers by generating ticket objects.
    Tickets are generated at random intervals.
    """
    if ticket_queue is None:
        ticket_queue = queue.Queue()
    
    print("=" * 60)
    print("TICKET GENERATION PHASE")
    print("=" * 60)
    
    for i in range(1, num_tickets + 1):
        ticket = Ticket(i)
        ticket_queue.put(ticket)
        print(f"✓ {ticket}")
        
        # Random interval between ticket generations (0.5 to 2 seconds)
        wait_time = random.uniform(0.5, 2.0)
        time.sleep(wait_time)
    
    print(f"\n✓ Total tickets generated: {num_tickets}\n")
    return ticket_queue


def process_tickets(ticket_queue):
    """
    Implement the serving system where tickets are dequeued and processed.
    Serving time may vary slightly.
    """
    print("=" * 60)
    print("TICKET PROCESSING PHASE")
    print("=" * 60)
    
    served_count = 0
    
    while not ticket_queue.empty():
        ticket = ticket_queue.get()
        
        # Variable serving time (1 to 3 seconds)
        serving_time = random.uniform(1.0, 3.0)
        
        print(f"\n✓ Now serving: {ticket}")
        print(f"  Serving time: {serving_time:.2f} seconds")
        time.sleep(serving_time)
        
        served_count += 1
        print(f"  ✓ Ticket #{ticket.ticket_number} completed")
    
    print(f"\n{'=' * 60}")
    print(f"✓ Total tickets served: {served_count}")
    print(f"{'=' * 60}\n")


def main():
    """
    Main function to run the ticketing system simulation.
    """
    print("\n" + "=" * 60)
    print("TICKETING SYSTEM SIMULATION")
    print("=" * 60 + "\n")
    
    # Configuration
    num_tickets = 5
    
    # Phase 1: Generate tickets
    ticket_queue = generate_tickets(num_tickets)
    
    # Phase 2: Process tickets
    process_tickets(ticket_queue)
    
    print("Simulation completed successfully!")


if __name__ == "__main__":
    main()
