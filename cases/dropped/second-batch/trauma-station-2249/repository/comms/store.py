from comms.models import Container, Item, Person

class Refused(Exception):
    pass

class Store:
    def __init__(self):
        self.containers = {}
        self.persons = {}
        self.items = {}

    def create_container(self, name, kind):
        c = Container(len(self.containers) + 1, name, kind)
        self.containers[c.id] = c
        return c

    def create_person(self, name, hand_container_ids):
        p = Person(len(self.persons) + 1, name, hand_container_ids)
        self.persons[p.id] = p
        return p

    def create_item(self, name, kind, container_id):
        self._container(container_id)
        item = Item(len(self.items) + 1, name, kind, container_id)
        self.items[item.id] = item
        return item

    def list_items(self, container_id):
        self._container(container_id)
        return [i for i in self.items.values() if i.container_id == container_id]

    def _container(self, container_id):
        if container_id not in self.containers:
            raise Refused("no such container")
        return self.containers[container_id]

    def _person(self, person_id):
        if person_id not in self.persons:
            raise Refused("no such person")
        return self.persons[person_id]

    def _item(self, item_id):
        if item_id not in self.items:
            raise Refused("no such item")
        return self.items[item_id]
