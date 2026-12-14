class Page:
    def __init__(self, title):
        self.title = title
        self.head = []
        self.body = []

    def add_style(self, css):
        self.head.append(f"<style>{css}</style>")

    def add_script(self, src):
        self.body.append(f'<script src="{src}"></script>')

    def add_body(self, html):
        self.body.append(html)

    def render(self):
        head = "".join(self.head)
        body = "".join(self.body)
        return f"<!DOCTYPE html><html><head><title>{self.title}</title>{head}</head><body>{body}</body></html>"
