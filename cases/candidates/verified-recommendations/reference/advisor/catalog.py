STATUSES = ("RECOMMENDED", "ALLOWED", "RESTRICTED", "BANNED")


class Refused(Exception):
    pass


class Product:
    def __init__(self, name, status, verified):
        self.name = name
        self.status = status
        self.verified = verified


class Catalog:
    def __init__(self):
        self.products = {}

    def add(self, name, status, verified=False):
        if status not in STATUSES:
            raise Refused("unknown status")
        self.products[name] = Product(name, status, verified)
        return self.products[name]

    def verify(self, name):
        self._product(name).verified = True

    def names(self):
        return sorted(self.products)

    def status_of(self, name):
        product = self._product(name)
        if product.status == "RECOMMENDED" and not product.verified:
            return "UNKNOWN"
        return product.status

    def recommended(self):
        return [n for n in self.names() if self.status_of(n) == "RECOMMENDED"]

    def warnings(self):
        return [n for n in self.names() if self.products[n].status in ("BANNED", "RESTRICTED")]

    def _product(self, name):
        if name not in self.products:
            raise Refused("no such product")
        return self.products[name]
