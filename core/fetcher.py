import asyncio
import aiohttp

class Fetcher:
    def __init__(
            self, 
            session: aiohttp.ClientSession, 
            semaphore: asyncio.Semaphore, 
            timeout: int = 20
        ):
        self.session = session
        self.semaphore = semaphore
        self.timeout = timeout

    async def get(self, url: str) -> str:
        async with self.semaphore:
            async with self.session.get(url) as response:
                response.raise_for_status()
                return await response.text()

    async def post(self, url: str, data: dict) -> str:
        async with self.semaphore:
            async with self.session.post(url=url, data=data) as response:
                response.raise_for_status()
                return await response.text()