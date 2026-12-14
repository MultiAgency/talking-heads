class Refused(Exception):
    pass


class Settings:
    def __init__(self, env):
        self.env = env
        self.log_level = env.get("SURVEY_LOG_LEVEL", "info")
        self.colour = env.get("SURVEY_COLOUR", "auto")
        if self.log_level not in ("debug", "info", "warning"):
            raise Refused("unknown log level")
