#!/usr/bin/env python3
"""Asynchronous generator that yields random numbers over time."""
import asyncio
import random
from typing import AsyncGenerator, Generator


async def async_generator() -> Generator[float, None, None]:
    """Yields 10 random numbers between 0 and 10, one per second."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
