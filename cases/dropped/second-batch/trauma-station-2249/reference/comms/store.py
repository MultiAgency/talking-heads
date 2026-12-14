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

    def pick_up(self, item_id, person_id):
        item = self._item(item_id)
        person = self._person(person_id)
        if item.kind == 'phone':
            self._check_phone_source(item, person)
        item.container_id = person.hand_container_ids[0]
        return item

    def hand_over(self, item_id, from_person_id, to_person_id):
        item = self._item(item_id)
        from_person = self._person(from_person_id)
        to_person = self._person(to_person_id)
        if item.kind == 'phone':
            self._check_phone_source(item, from_person)
        item.container_id = to_person.hand_container_ids[0]
        return item

    def pick_up_radio(self, item_id, person_id):
        item = self._item(item_id)
        person = self._person(person_id)
        item.container_id = person.hand_container_ids[0]
        return item

    def _check_phone_source(self, item, person):
        holder_ids = [c.id for c in self.containers.values() if c.kind == 'rotary_holder']
        if item.container_id not in holder_ids and item.container_id not in person.hand_container_ids:
            raise Refused("a phone can only be picked up from a rotary holder or a hand")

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
