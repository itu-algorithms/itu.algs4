import random
import unittest
from typing import TypeAlias

from itu.algs4.errors import NoSuchElementException
from itu.algs4.fundamentals.stack import FixedCapacityStack, ResizingArrayStack, Stack

StackType: TypeAlias = FixedCapacityStack[int] | ResizingArrayStack[int] | Stack[int]


class TestStack(unittest.TestCase):
    def test_is_empty(self) -> None:
        stacks: list[StackType] = [
            FixedCapacityStack(0),
            FixedCapacityStack(1),
            FixedCapacityStack(7),
            ResizingArrayStack(),
            Stack(),
        ]
        for stack in stacks:
            with self.subTest(stack=type(stack).__name__):
                self.assertTrue(stack.is_empty())

    def test_push_pop_once(self) -> None:
        stacks: list[StackType] = [
            FixedCapacityStack(1),
            FixedCapacityStack(7),
            ResizingArrayStack(),
            Stack(),
        ]
        for stack in stacks:
            with self.subTest(stack=type(stack).__name__):
                stack.push(83)
                self.assertFalse(stack.is_empty())
                self.assertEqual(stack.pop(), 83)
                self.assertTrue(stack.is_empty())

    def test_error_beyond_capacity(self) -> None:
        for capacity in range(10):
            with self.subTest(capacity=capacity):
                stack: FixedCapacityStack[int] = FixedCapacityStack(capacity)
                for i in range(capacity):
                    stack.push(i)
                with self.assertRaises(IndexError):
                    stack.push(99)

    def test_random_pushpop_sequence(self) -> None:
        stacks: list[StackType] = [FixedCapacityStack(100), ResizingArrayStack(), Stack()]
        seeds = [3928, 1928, 39211, 419901]
        for stack in stacks:
            for seed in seeds:
                with self.subTest(stack=type(stack).__name__, seed=seed):
                    random.seed(seed)
                    L = list(range(100))
                    random.shuffle(L)
                    for i in L:
                        stack.push(i)
                    L.reverse()
                    for i in L:
                        self.assertEqual(stack.pop(), i)
                    self.assertTrue(stack.is_empty())

    def test_pop_empty_error(self) -> None:
        stacks: list[StackType] = [
            FixedCapacityStack(1),
            ResizingArrayStack(),
            Stack(),
        ]
        for stack in stacks:
            with self.subTest(stack=type(stack).__name__):
                with self.assertRaises(NoSuchElementException):
                    stack.pop()

    def test_peek(self) -> None:
        stack: Stack[int] = Stack()
        stack.push(42)
        self.assertEqual(stack.peek(), 42)
        self.assertEqual(stack.size(), 1)
        self.assertEqual(stack.peek(), 42)
        stack.push(99)
        self.assertEqual(stack.peek(), 99)
        stack.pop()
        self.assertEqual(stack.peek(), 42)

    def test_peek_empty_error(self) -> None:
        stack: Stack[int] = Stack()
        with self.assertRaises(NoSuchElementException):
            stack.peek()

    def test_repr(self) -> None:
        stack: Stack[int] = Stack()
        self.assertEqual(repr(stack), "")
        stack.push(1)
        self.assertEqual(repr(stack), "1")
        stack.push(2)
        self.assertEqual(repr(stack), "2 1")
        stack.push(3)
        self.assertEqual(repr(stack), "3 2 1")

    def test_len(self) -> None:
        stacks: list[StackType] = [
            FixedCapacityStack(5),
            ResizingArrayStack(),
            Stack(),
        ]
        for stack in stacks:
            with self.subTest(stack=type(stack).__name__):
                self.assertEqual(len(stack), 0)
                stack.push(10)
                self.assertEqual(len(stack), 1)
                stack.push(20)
                self.assertEqual(len(stack), 2)
                stack.pop()
                self.assertEqual(len(stack), 1)

    def test_size(self) -> None:
        stacks: list[StackType] = [
            FixedCapacityStack(5),
            ResizingArrayStack(),
            Stack(),
        ]
        for stack in stacks:
            with self.subTest(stack=type(stack).__name__):
                self.assertEqual(stack.size(), 0)
                stack.push(10)
                self.assertEqual(stack.size(), 1)
                stack.push(20)
                self.assertEqual(stack.size(), 2)
                stack.pop()
                self.assertEqual(stack.size(), 1)

    def test_resizing_array_stack_iter(self) -> None:
        stack: ResizingArrayStack[int] = ResizingArrayStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        items = list(stack)
        self.assertEqual(items, [3, 2, 1])

    def test_resizing_array_stack_shrink(self) -> None:
        stack: ResizingArrayStack[int] = ResizingArrayStack()
        for i in range(20):
            stack.push(i)
        self.assertEqual(stack.size(), 20)
        for _ in range(15):
            stack.pop()
        self.assertEqual(stack.size(), 5)
        self.assertEqual(stack.pop(), 4)
