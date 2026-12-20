class PageCache:
    def __init__(self):
        self._pages = {}

    def store_page(self, page, page_size, items):
        self._pages[page] = list(items)

    def get_page(self, page, page_size):
        return self._pages.get(page)
