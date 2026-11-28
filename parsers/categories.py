from core.fetcher import Fetcher

from selectolax.lexbor import LexborHTMLParser

MOVIE_CATEGORIES = 'https://www.kinopoisk.ru/lists/categories/movies/8/'

class Categories:
    def __init__(self, cat_url:str=MOVIE_CATEGORIES):
        self.cat_url = cat_url

    async def get_categories(self, fetcher: Fetcher) -> dict:
        res = {}

        html = await fetcher.get(self.cat_url)
        tree = LexborHTMLParser(html)

        categories = tree.css(".styles_root__UxY0v")

        for category in categories:
            href = category.attributes.get("href")
            title = category.css_first("span").inner_html
            res.update({title: href})

        return res