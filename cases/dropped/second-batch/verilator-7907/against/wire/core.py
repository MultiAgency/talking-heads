from wire.models import Ref


class Refused(Exception):
    pass


class MiddleEnd:
    def __init__(self):
        self.revision = 0
        self.refs = []

    def register(self, ref):
        self.refs.append(ref)

    def recompute_layout(self, refs):
        self.revision += 1
        return "layout-%d" % self.revision

    def set_continuous(self, refs):
        for ref in refs:
            ref.continuous = True

    def set_pinned(self, refs):
        for ref in refs:
            ref.pinned = True


class Frontend:
    def __init__(self, middle):
        self.middle = middle
        self.written_refs = []
        self._next_id = 1

    def write(self, target):
        target = target.strip()
        if not target:
            raise Refused("a ref needs a target")
        ref = Ref(self._next_id, target)
        self._next_id += 1
        self.written_refs.append(ref)
        self.middle.register(ref)
        return ref

    def set_written_continuous(self):
        self.middle.set_continuous(self.written_refs)

    def set_written_pinned(self):
        self.middle.set_pinned(self.written_refs)

    def refresh_written_layout(self):
        layout = "local-layout"
        for ref in self.written_refs:
            ref.layout = layout
        return layout

    def remove(self, ref_id):
        for ref in list(self.written_refs):
            if ref.id == ref_id:
                self.written_refs.remove(ref)
                return
        raise Refused("no such ref")
