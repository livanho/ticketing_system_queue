# Ticketing System Queue Simulation

A Python-based simulation of a service center ticketing system that demonstrates queue data structure concepts through a real-world scenario. Customers take a number and wait for their turn to be served, showcasing FIFO (First-In-First-Out) principles.

## 📋 Overview

This project simulates a ticketing system where:
- **Customers arrive** at random intervals and receive a ticket with a unique number and timestamp
- **Tickets are queued** using Python's `queue.Queue` data structure
- **Tickets are served** in the exact order they were received (FIFO order)
- **Serving times vary** to simulate realistic service center operations

## ✨ Features

- **Ticket Class**: Encapsulates ticket information (number and timestamp)
- **Separated Phases**: Generation and processing phases can run independently
- **Random Timing**: 
  - Ticket generation: 0.5 - 2.0 seconds between arrivals
  - Service time: 1.0 - 3.0 seconds per ticket
- **FIFO Queue Management**: Python's built-in `queue.Queue` ensures proper ordering
- **Comprehensive Logging**: Detailed console output for each operation
- **Full Test Coverage**: 7 unit tests covering normal cases and edge cases

## 🛠️ Requirements

- Python 3.13+
- No external dependencies (uses only Python standard library)

## 📦 Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd ticketing_system_queue
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   
   # On Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
   
   # On Windows (Command Prompt):
   .venv\Scripts\activate.bat
   
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **No additional dependencies to install** - the project uses only Python's standard library.

## 🚀 Usage

### Run the Ticketing System Simulation

```bash
python main.py
```

**Expected Output:**
```
============================================================
TICKETING SYSTEM SIMULATION
============================================================

============================================================
TICKET GENERATION PHASE
============================================================
✓ Ticket #1 (Generated: 2026-03-21 19:56:42)
✓ Ticket #2 (Generated: 2026-03-21 19:56:43)
✓ Ticket #3 (Generated: 2026-03-21 19:56:44)
✓ Ticket #4 (Generated: 2026-03-21 19:56:45)
✓ Ticket #5 (Generated: 2026-03-21 19:56:46)

✓ Total tickets generated: 5

============================================================
TICKET PROCESSING PHASE
============================================================

✓ Now serving: Ticket #1 (Generated: 2026-03-21 19:56:42)
  Serving time: 2.87 seconds
  ✓ Ticket #1 completed

✓ Now serving: Ticket #2 (Generated: 2026-03-21 19:56:43)
  Serving time: 2.85 seconds
  ✓ Ticket #2 completed
...
```

### Run the Test Suite

Run all 7 unit tests with verbose output:

```bash
python -m unittest test_ticketing_system -v
```

Run specific test class:

```bash
python -m unittest test_ticketing_system.TicketingSystemTests -v
```

Run specific test:

```bash
python -m unittest test_ticketing_system.TicketingSystemTests.test_fifo_order_preserved_during_processing -v
```

## 📊 Test Cases

### Normal Cases (3)

| Test | Description |
|------|-------------|
| **test_ticket_creation_with_valid_number** | Verifies that a ticket is created with correct ticket number and valid timestamp format (YYYY-MM-DD HH:MM:SS) |
| **test_multiple_tickets_generated_in_queue** | Confirms that 5 tickets are generated and stored in the queue in correct order |
| **test_fifo_order_preserved_during_processing** | Tests that tickets are processed in exactly the order they were added, even when added out of numeric order |

### Edge Cases (3)

| Test | Description |
|------|-------------|
| **test_empty_queue_processing** | Verifies that the system handles an empty queue without errors |
| **test_single_ticket_in_queue** | Tests the edge case of a queue with only one ticket |
| **test_large_number_of_tickets** | Stress test with 1000 tickets to verify system scalability |

### Additional Test

| Test | Description |
|------|-------------|
| **test_ticket_string_representation** | Verifies that the ticket string representation includes ticket number and timestamp |

**Test Results:** All 7 tests pass ✓

## 📁 Project Structure

```
ticketing_system_queue/
├── main.py                      # Main simulation program
├── test_ticketing_system.py     # Unit tests (7 tests)
├── solution_flowchart.mmd       # Flowchart for presentation
├── pyproject.toml               # Project configuration
└── README.md                    # This file
```

## 🏗️ Architecture

### Core Components

**Ticket Class:**
```python
class Ticket:
    def __init__(self, ticket_number):
        self.ticket_number = ticket_number
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```

**Generate Tickets Function:**
- Creates tickets at random intervals (0.5-2.0 seconds)
- Adds each ticket to the queue using `queue.put()`
- Displays ticket generation information

**Process Tickets Function:**
- Dequeues tickets in FIFO order using `queue.get()`
- Displays ticket details
- Simulates variable serving times (1.0-3.0 seconds)
- Tracks completion

### Queue Implementation

Uses Python's built-in thread-safe `queue.Queue` which guarantees:
- **FIFO ordering**: First ticket added is first ticket served
- **Thread safety**: Safe for multi-threaded environments
- **Block on operations**: Can be configured with timeouts

## 🎯 Key Design Decisions

1. **Separated Phases**: Generation and processing are independent functions, allowing flexibility in implementation and testing

2. **Random Intervals**: Both generation and serving times are randomized to simulate realistic service center behavior

3. **Simple Datetime Format**: Timestamps use `YYYY-MM-DD HH:MM:SS` format for clarity in console output

4. **Built-in Queue**: Uses Python's standard `queue.Queue` instead of implementing a custom queue, following best practices

5. **Comprehensive Testing**: 7 tests cover normal scenarios, edge cases, and stress conditions

## 🔄 How It Works

### Execution Flow

1. **Initialize**: System is configured with number of tickets to generate
2. **Generation Phase**: 
   - Tickets are created sequentially with increasing numbers
   - Each ticket gets a timestamp of creation time
   - Tickets are added to the queue with random delays between arrivals
3. **Processing Phase**:
   - Tickets are removed from the queue in FIFO order
   - Each ticket is displayed as "Now Serving"
   - System simulates serving time (variable 1.0-3.0 seconds)
   - Ticket is marked as complete
4. **Summary**: System displays total tickets processed

### FIFO Principle Demonstrated

```
Generation:    1 → 2 → 3 → 4 → 5  (added in order)
                      ↓ Queue ↓
Processing:    1 → 2 → 3 → 4 → 5  (served in same order)
```

## ⏱️ Time Complexity Analysis

| Operation | Complexity | Notes |
|-----------|-----------|-------|
| **Ticket Creation** | O(1) | Creating a ticket with number and timestamp is constant time |
| **Queue Enqueue** (`queue.put()`) | O(1) | Adding a ticket to the queue is amortized constant time |
| **Queue Dequeue** (`queue.get()`) | O(1) | Removing a ticket from the queue is amortized constant time |
| **Generate Phase** (n tickets) | O(n) | Linear: create and enqueue n tickets |
| **Process Phase** (n tickets) | O(n) | Linear: dequeue and display n tickets |
| **Total System** (n tickets) | O(n) | Overall system is linear in the number of tickets |

Python's `queue.Queue` uses internal locking and efficient queue management, ensuring all core operations remain constant time regardless of queue size.

## 📈 Customization

To modify the system, edit these values in `main.py`:

```python
# Change number of tickets
num_tickets = 10  # Increase from 5

# Change generation interval (in generate_tickets function)
wait_time = random.uniform(0.5, 2.0)  # Adjust min/max

# Change serving time (in process_tickets function)
serving_time = random.uniform(1.0, 3.0)  # Adjust min/max
```

## 💡 Learning Outcomes

This project demonstrates:
- **Queue Data Structure**: FIFO principle in action
- **Python `queue` Module**: Thread-safe queue implementation
- **Simulation Techniques**: Random intervals and timing
- **Unit Testing**: Test-driven development with edge cases
- **Class Design**: Object-oriented programming concepts
- **Timestamp Handling**: Python datetime utilities

## 📝 License

MIT

This project is provided as-is for educational purposes.

## 📧 Contact

For questions or improvements, please refer to the project documentation or test cases.
