#!/usr/bin/env python3
"""Creates asyncio tasks that wrap the wait_random coroutine."""
import asyncio

wait_random = __import__('0-basic_async_syntax').wait_random


def task_wait_random(max_delay: int) -> asyncio.Task:
    """Returns an asyncio.Task that runs wait_random with max_delay."""
    return asyncio.create_task(wait_random(max_delay))
