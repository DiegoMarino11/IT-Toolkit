class PageManager:

    def __init__(self):
        self.pages = {}

    def add(self, name, page):
        self.pages[name] = page

    def show(self, name):

        for page in self.pages.values():
            page.grid_remove()

        self.pages[name].grid()