"""Regression test: the nemo kernel must answer kernel_info quickly.

Guards against ipykernel version regressions: ipykernel 7.3.0 hangs on
kernel_info_request over the shell channel in this environment (verified
independently against the stock ipykernel_launcher, not just NemoKernel),
while ipykernel 6.x answers immediately. See pyproject.toml's
``ipykernel<7`` pin.

Run: .venv/bin/python -m pytest tests/test_kernel_startup.py
"""

from __future__ import annotations

import asyncio

from jupyter_client import AsyncKernelManager

READY_TIMEOUT = 15


async def _start_and_wait_ready(kernel_name: str) -> None:
    km = AsyncKernelManager(kernel_name=kernel_name)
    await km.start_kernel()
    kc = km.client()
    kc.start_channels()
    try:
        await kc.wait_for_ready(timeout=READY_TIMEOUT)
    finally:
        kc.stop_channels()
        await km.shutdown_kernel(now=True)


def test_kernel_answers_kernel_info() -> None:
    asyncio.run(_start_and_wait_ready("nemo"))
