class Book:
    def __init__(self, title, pages):
        self._title = title
        self._pages = pages

    @property
    def title(self):
        return self._title

    @property
    def pages(self):
        return self._pages

    def __str__(self):
        return f"'{self.title}' ({self.pages} pages)"

    def __eq__(self, other):
        if not isinstance(other, Book): return NotImplemented
        return self.pages == other.pages

    def __lt__(self, other):
        if not isinstance(other, Book): return NotImplemented
        return self.pages < other.pages

    def __le__(self, other):
        if not isinstance(other, Book): return NotImplemented
        return self.pages <= other.pages