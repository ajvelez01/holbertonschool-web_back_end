# Python - Async

## 0. The basics of async

- `0-basic_async_syntax.py`: coroutine `wait_random` that waits a random delay between 0 and `max_delay` seconds and returns it.

## 1. Concurrent coroutines

- `1-concurrent_coroutines.py`: coroutine `wait_n` that spawns `wait_random` n times and returns the delays in ascending order without using `sort()`.

## 2. Measure the runtime

- `2-measure_runtime.py`: function `measure_time` that returns the total runtime of `wait_n(n, max_delay)` divided by n.

## 3. Tasks

- `3-tasks.py`: function `task_wait_random` that returns an `asyncio.Task` wrapping `wait_random(max_delay)`.

## 4. Tasks with wait_n

- `4-tasks.py`: coroutine `task_wait_n` that spawns n `task_wait_random` tasks and returns their delays in ascending order without using `sort()`.