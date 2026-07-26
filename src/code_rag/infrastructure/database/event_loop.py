import asyncio
import selectors
import sys


def create_compatible_event_loop() -> asyncio.AbstractEventLoop:
    if sys.platform == "win32":
        event_loop = asyncio.SelectorEventLoop(
            selectors.SelectSelector()
        )
    else:
        event_loop = asyncio.new_event_loop()

    asyncio.set_event_loop(event_loop)

    return event_loop