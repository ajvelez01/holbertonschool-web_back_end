#!/usr/bin/env python3
"""Basic async coroutine that waits a random delay before returning it."""
import asyncio
import random


async def wait_random(max_delay: int = 10) -> float:
    """Waits a random delay between 0 and max_delay seconds and returns it."""
    delay = random.uniform(0, max_delay)
    await asyncio.sleep(delay)
    return delay
