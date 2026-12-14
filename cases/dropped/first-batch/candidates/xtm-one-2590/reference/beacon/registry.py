from beacon.models import Monitor, Record, Signal


class Refused(Exception):
    pass


class Registry:
    def __init__(self):
        self.monitors = {}
        self.records = {}
        self.signals = {}

    def add_monitor(self, name, route, min_score=0):
        if not name.strip():
            raise Refused('a monitor needs a name')
        monitor = Monitor(len(self.monitors) + 1, name.strip(), route, min_score)
        self.monitors[monitor.id] = monitor
        return monitor

    def set_monitor_enabled(self, monitor_id, enabled):
        self._monitor(monitor_id).enabled = enabled

    def receive(self, route, record_id, score):
        if record_id in self.records:
            raise Refused('record already received')
        record = Record(record_id, route, score)
        self.records[record_id] = record
        self._emit(record)
        return record

    def purge_signals(self, route):
        self.signals = {
            signal_id: signal
            for signal_id, signal in self.signals.items()
            if self.records[signal.record_id].route != route
        }

    def resync(self, route, records):
        self.purge_signals(route)
        out = []
        for record_id, score in records:
            if record_id in self.records:
                record = self.records[record_id]
            else:
                record = Record(record_id, route, score)
                self.records[record_id] = record
            self._emit(record)
            out.append(record)
        return out

    def replay(self, record_id):
        record = self._record(record_id)
        self._emit(record)
        return record

    def resync_preview(self, route, records):
        report = []
        for record_id, score in records:
            record = Record(record_id, route, score)
            for monitor in self.monitors.values():
                if monitor.route != record.route:
                    reason = 'other route'
                elif not monitor.enabled:
                    reason = 'disabled'
                elif record.score < monitor.min_score:
                    reason = 'score below threshold'
                else:
                    reason = 'matched'
                report.append({
                    'record_id': record.id,
                    'monitor_id': monitor.id,
                    'matched': reason == 'matched',
                    'reason': reason,
                })
        return report

    def list_signals(self, route=None, record_id=None):
        found = []
        for signal in self.signals.values():
            record = self.records[signal.record_id]
            if route is not None and record.route != route:
                continue
            if record_id is not None and signal.record_id != record_id:
                continue
            found.append(signal)
        return found

    def _emit(self, record):
        for monitor in self.monitors.values():
            if self._matches(monitor, record):
                self._add_signal(monitor, record)

    def _matches(self, monitor, record):
        return (
            monitor.route == record.route
            and monitor.enabled
            and record.score >= monitor.min_score
        )

    def _add_signal(self, monitor, record):
        signal = Signal(len(self.signals) + 1, monitor.id, record.id, record.score)
        self.signals[signal.id] = signal
        return signal

    def _monitor(self, monitor_id):
        if monitor_id not in self.monitors:
            raise Refused('no such monitor')
        return self.monitors[monitor_id]

    def _record(self, record_id):
        if record_id not in self.records:
            raise Refused('no such record')
        return self.records[record_id]
