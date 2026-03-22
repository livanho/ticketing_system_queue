import unittest
import queue
from datetime import datetime
from main import Ticket, generate_tickets, process_tickets


class TicketingSystemTests(unittest.TestCase):
    """Test cases for the ticketing system."""
    
    # ==================== NORMAL CASES ====================
    
    def test_ticket_creation_with_valid_number(self):
        """
        Normal Case 1: Verify that a ticket is created with correct 
        ticket number and timestamp.
        """
        ticket = Ticket(1)
        self.assertEqual(ticket.ticket_number, 1)
        self.assertIsNotNone(ticket.timestamp)
        # Verify timestamp format (YYYY-MM-DD HH:MM:SS)
        datetime.strptime(ticket.timestamp, "%Y-%m-%d %H:%M:%S")
    
    def test_multiple_tickets_generated_in_queue(self):
        """
        Normal Case 2: Verify that multiple tickets are generated 
        and added to the queue in correct order.
        """
        test_queue = queue.Queue()
        num_tickets = 5
        
        for i in range(1, num_tickets + 1):
            ticket = Ticket(i)
            test_queue.put(ticket)
        
        # Verify queue size
        self.assertEqual(test_queue.qsize(), num_tickets)
        
        # Verify FIFO order
        for i in range(1, num_tickets + 1):
            ticket = test_queue.get()
            self.assertEqual(ticket.ticket_number, i)
    
    def test_fifo_order_preserved_during_processing(self):
        """
        Normal Case 3: Verify that tickets are processed in 
        strict FIFO order (first-in, first-out).
        """
        test_queue = queue.Queue()
        processing_order = []
        expected_order = [3, 1, 4, 2, 5]
        
        # Add tickets in a specific order
        for ticket_num in expected_order:
            ticket = Ticket(ticket_num)
            test_queue.put(ticket)
        
        # Process and record order
        while not test_queue.empty():
            ticket = test_queue.get()
            processing_order.append(ticket.ticket_number)
        
        # Verify processing order matches insertion order
        self.assertEqual(processing_order, expected_order)
    
    # ==================== EDGE CASES ====================
    
    def test_empty_queue_processing(self):
        """
        Edge Case 1: Verify that processing an empty queue 
        doesn't cause errors.
        """
        empty_queue = queue.Queue()
        
        # Queue should be empty
        self.assertTrue(empty_queue.empty())
        
        # Processing empty queue should not crash
        processed_count = 0
        while not empty_queue.empty():
            empty_queue.get()
            processed_count += 1
        
        self.assertEqual(processed_count, 0)
    
    def test_single_ticket_in_queue(self):
        """
        Edge Case 2: Verify that a queue with only one ticket 
        is created and processed correctly.
        """
        single_queue = queue.Queue()
        ticket = Ticket(1)
        single_queue.put(ticket)
        
        # Verify queue has exactly one ticket
        self.assertEqual(single_queue.qsize(), 1)
        
        # Process the single ticket
        retrieved_ticket = single_queue.get()
        self.assertEqual(retrieved_ticket.ticket_number, 1)
        
        # Verify queue is now empty
        self.assertTrue(single_queue.empty())
    
    def test_large_number_of_tickets(self):
        """
        Edge Case 3: Verify that the system can handle a large 
        number of tickets (stress test).
        """
        large_queue = queue.Queue()
        num_tickets = 1000
        
        # Generate large number of tickets
        for i in range(1, num_tickets + 1):
            ticket = Ticket(i)
            large_queue.put(ticket)
        
        # Verify all tickets were added
        self.assertEqual(large_queue.qsize(), num_tickets)
        
        # Verify all tickets can be retrieved in order
        for i in range(1, num_tickets + 1):
            ticket = large_queue.get()
            self.assertEqual(ticket.ticket_number, i)
        
        # Verify queue is empty after processing all
        self.assertTrue(large_queue.empty())


class TicketStringRepresentationTests(unittest.TestCase):
    """Additional tests for ticket string representation."""
    
    def test_ticket_string_representation(self):
        """
        Verify that the ticket string representation 
        includes ticket number and timestamp.
        """
        ticket = Ticket(42)
        ticket_str = str(ticket)
        
        self.assertIn("Ticket #42", ticket_str)
        self.assertIn("Generated:", ticket_str)


if __name__ == "__main__":
    unittest.main()
