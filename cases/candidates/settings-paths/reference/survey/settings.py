class Refused(Exception):
    pass


class Settings:
    def __init__(self, env):
        self.env = env
        self.log_level = env.get("SURVEY_LOG_LEVEL", "info")
        self.colour = env.get("SURVEY_COLOUR", "auto")
        if self.log_level not in ("debug", "info", "warning"):
            raise Refused("unknown log level")
        self.catalog = self._given("SURVEY_CATALOG")
        self.output_dir = self._given("SURVEY_OUTPUT")
        self.workers = int(env.get("SURVEY_WORKERS", "4"))

    def _given(self, name):
        value = self.env.get(name, "").strip()
        if not value:
            raise Refused(f"{name} must be set")
        return value
