import unittest

from itu.algs4.errors.errors import NoSuchElementException
from itu.algs4.fundamentals.queue import Queue


class TestQueue(unittest.TestCase):
    def test_empty_on_construction(self) -> None:
        q: Queue[int] = Queue()
        self.assertTrue(q.is_empty())
        self.assertEqual(q.size(), 0)

    def test_fifo_order(self) -> None:
        q: Queue[int] = Queue()
        for x in [1, 2, 3]:
            q.enqueue(x)
        self.assertEqual([q.dequeue(), q.dequeue(), q.dequeue()], [1, 2, 3])

    def test_peek_does_not_remove(self) -> None:
        q: Queue[int] = Queue()
        q.enqueue(42)
        self.assertEqual(q.peek(), 42)
        self.assertEqual(q.peek(), 42)
        self.assertEqual(q.size(), 1)

    def test_dequeue_empty_raises(self) -> None:
        q: Queue[int] = Queue()
        with self.assertRaises(NoSuchElementException):
            q.dequeue()

    def test_iter_fifo_order(self) -> None:
        q: Queue[int] = Queue()
        for x in [1, 2, 3]:
            q.enqueue(x)
        self.assertEqual(list(q), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
