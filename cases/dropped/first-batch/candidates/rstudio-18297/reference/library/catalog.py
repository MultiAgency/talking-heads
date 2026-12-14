from library.models import Book, Member


class Refused(Exception):
    pass


class Catalog:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, title, author, subtitle=None):
        if not title.strip():
            raise Refused("a book needs a title")
        if not author.strip():
            raise Refused("a book needs an author")
        book = Book(len(self.books) + 1, title.strip(), author.strip(), subtitle)
        self.books[book.id] = book
        return book

    def add_member(self, name, last_name=None):
        if not name.strip():
            raise Refused("a member needs a name")
        member = Member(len(self.members) + 1, name.strip(), last_name)
        self.members[member.id] = member
        return member

    def list_books(self):
        return list(self.books.values())

    def list_members(self):
        return list(self.members.values())

    def sorted_members(self):
        return sorted(
            self.members.values(),
            key=lambda member: (member.last_name or "").lower(),
        )

    def set_subtitle(self, book_id, subtitle):
        book = self._book(book_id)
        if subtitle is None:
            book.subtitle = None
            return book
        if not subtitle.strip():
            raise Refused("a subtitle cannot be blank")
        book.subtitle = subtitle.strip()
        return book

    def _book(self, book_id):
        if book_id not in self.books:
            raise Refused("no such book")
        return self.books[book_id]

    def _member(self, member_id):
        if member_id not in self.members:
            raise Refused("no such member")
        return self.members[member_id]
