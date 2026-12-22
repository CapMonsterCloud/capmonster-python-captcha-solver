"""Runs one example against the local mock API: python examples_runner.py <example.py>

Used by check_examples.py. The mock URL comes from EXAMPLES_MOCK_URL. The runner only redirects the
SDK to the mock (default service_url) and removes the polling pauses; the example code runs unchanged.
"""
import asyncio
import os
import runpy
import sys

from capmonstercloudclient import ClientOptions

mock_url = os.environ["EXAMPLES_MOCK_URL"]

_init = ClientOptions.__init__


def _patched_init(self, **data):
    data.setdefault("service_url", mock_url)
    _init(self, **data)


ClientOptions.__init__ = _patched_init

_sleep = asyncio.sleep


async def _fast_sleep(delay, *args, **kwargs):
    return await _sleep(0, *args, **kwargs)


asyncio.sleep = _fast_sleep

runpy.run_path(sys.argv[1], run_name="__main__")
