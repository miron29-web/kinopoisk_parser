from core.fetcher import Fetcher

from selectolax.lexbor import LexborHTMLParser
from urllib.parse import urlsplit

MOVIE_CATEGORIES = 'https://www.kinopoisk.ru/lists/categories/movies/8/'

class Categories:
    def __init__(self, cat_url:str=MOVIE_CATEGORIES):
        self.cat_url = cat_url

    async def get_categories(self, fetcher: Fetcher) -> dict:
        res = {}

        html = await fetcher.get(self.cat_url)
        if html:
            tree = LexborHTMLParser(html)

            categories = tree.css(".styles_root__UxY0v")

            if categories:
                for category in categories:
                    href = urlsplit(category.attributes.get("href")).path
                    title = category.css_first("span").inner_html

                    res.update({title: href})

                return res
            else:
                print("Не получилось найти блок категорий")
        return {}