from tracker.models import Item, Project


class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.projects = {}
        self.items = {}

    def create_project(self, name, owner):
        if not name.strip():
            raise Refused("a project needs a name")
        project = Project(len(self.projects) + 1, name.strip(), owner)
        self.projects[project.id] = project
        return project

    def archive_project(self, project_id):
        self._project(project_id).archived = True

    def list_projects(self, include_archived=False):
        return [p for p in self.projects.values() if include_archived or not p.archived]

    def add_item(self, project_id, title):
        self._project(project_id)
        if not title.strip():
            raise Refused("an item needs a title")
        item = Item(len(self.items) + 1, project_id, title.strip())
        self.items[item.id] = item
        return item

    def rename_item(self, item_id, title):
        item = self._item(item_id)
        self._writable(item.project_id)
        if not title.strip():
            raise Refused("an item needs a title")
        item.title = title.strip()
        return item

    def move_item(self, item_id, project_id):
        item = self._item(item_id)
        self._writable(item.project_id)
        self._writable(project_id)
        item.project_id = project_id
        return item

    def set_closing_note(self, project_id, note):
        if self._project(project_id).archived:
            raise Refused("an archived project is read-only")
        self._project(project_id).closing_note = note.strip()

    def complete_item(self, item_id):
        self._item(item_id).done = True

    def list_items(self, project_id):
        self._project(project_id)
        return [i for i in self.items.values() if i.project_id == project_id]

    def _writable(self, project_id):
        self._project(project_id)

    def _project(self, project_id):
        if project_id not in self.projects:
            raise Refused("no such project")
        return self.projects[project_id]

    def _item(self, item_id):
        if item_id not in self.items:
            raise Refused("no such item")
        return self.items[item_id]
