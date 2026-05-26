import unittest
from data_structures.stack import Stack
from data_structures.queue import Queue
from algorithms.searching import binary_search
from algorithms.sorting import merge_sort


class TestDSAndAlgo(unittest.TestCase):
    def test_stack_and_queue(self):
        s = Stack(); s.push(1); s.push(2)
        self.assertEqual(s.pop(), 2)
        q = Queue(); q.enqueue('a'); q.enqueue('b')
        self.assertEqual(q.dequeue(), 'a')

    def test_search_and_sort(self):
        self.assertEqual(merge_sort([4, 1, 3, 2]), [1, 2, 3, 4])
        self.assertEqual(binary_search([1, 2, 3, 4], 3), 2)
