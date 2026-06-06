import asyncio
import importlib.resources
import unittest

from cricdata._session import AsyncSession


class FakeAsyncTransport:
    def __init__(self):
        self.closed = False

    async def close(self):
        self.closed = True


class AsyncSessionTests(unittest.TestCase):
    def test_aclose_awaits_transport_close(self):
        session = AsyncSession()
        transport = FakeAsyncTransport()
        session._session = transport

        asyncio.run(session.aclose())

        self.assertTrue(transport.closed)


class PackageTypingTests(unittest.TestCase):
    def test_py_typed_marker_is_packaged(self):
        marker = importlib.resources.files("cricdata").joinpath("py.typed")

        self.assertTrue(marker.is_file())


if __name__ == "__main__":
    unittest.main()
