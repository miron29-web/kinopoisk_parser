import asyncio
import aiohttp

import json
import re

from core.fetcher import Fetcher
from parsers.categories import Categories
from storage.json import JsonStorage

HEADERS = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36",
    "accept":"*/*",
    "accept-language":"ru,en;q=0.9",
    "accept-encoding":"gzip, deflate, br, zstd",
    "sec-fetch-dest":"document"
}

MAX_REQUESTS = 10
REQUEST_TIMEOUT = 20

BASE_URL = 'https://www.kinopoisk.ru/'

async def main():
    semaphore = asyncio.Semaphore(MAX_REQUESTS)
    timeout = aiohttp.ClientTimeout(REQUEST_TIMEOUT)

    async with aiohttp.ClientSession(headers=HEADERS, timeout=timeout) as session:
        fetcher = Fetcher(
            session=session, 
            semaphore=semaphore, 
            timeout=REQUEST_TIMEOUT
        )

        res = await fetcher.get(BASE_URL)

        config = re.search(r"\bvar\s+it\s*=\s*(\{[^;]*\})\s*;", res)
        container = re.search(r"element2\.value\s*=\s*'([^']+)'", res) 

        if config and container:
            settings = json.loads(config[1])
            post_url = settings["host"]

            data = {
                "retpath": settings["retpath"],
                "container": container[1],
                "dzen": "1"
            }

            await fetcher.post(post_url, data=data) # Отправка пост запроса с данными для доступа к сайту

            cat = Categories()
            jsn_storage = JsonStorage()

            categories_data = await cat.get_categories(fetcher)
            save = jsn_storage.save(data=categories_data, file_path="./data/categories.json")
            if save: 
                print("Категории успешно сохранены") 
            else: 
                print("Не получилось сохранить категории")

if __name__ == '__main__':
    asyncio.run(main())

