# Python - Async Comprehension

## 0. Async Generator

- `0-async_generator.py`: coroutine `async_generator` that yields 10 random numbers between 0 and 10, waiting one second before each.

## 1. Async Comprehensions

- `1-async_comprehension.py`: coroutine `async_comprehension` that collects 10 random numbers from `async_generator` with an async comprehension and returns them.

## 2. Run time for four parallel comprehensions

- `2-measure_runtime.py`: coroutine `measure_runtime` that runs four `async_comprehension` calls in parallel with `asyncio.gather` and returns the total runtime, about 10 seconds because the waits overlap.
