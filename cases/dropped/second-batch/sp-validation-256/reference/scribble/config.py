import os
from dataclasses import dataclass, field
from typing import Dict


class ConfigError(Exception):
    pass


PACKAGE_DIR = os.path.dirname(__file__)


@dataclass
class Settings:
    title: str
    theme: str
    env: Dict[str, str] = field(default_factory=dict, repr=False)

    @classmethod
    def load(cls, env=None):
        env = os.environ if env is None else env
        return cls(
            env.get('BRIEF_TITLE', 'Untitled brief'),
            env.get('BRIEF_THEME', 'plain'),
            dict(env),
        )

    def assets_dir(self):
        return os.path.join(PACKAGE_DIR, 'assets')

    def templates_dir(self):
        value = self.env.get('BRIEF_TEMPLATES')
        if not value:
            raise ConfigError('BRIEF_TEMPLATES is required')
        return value

    def output_dir(self):
        value = self.env.get('BRIEF_OUTPUT')
        if not value:
            raise ConfigError('BRIEF_OUTPUT is required')
        return value

    def style_path(self):
        value = self.env.get('BRIEF_STYLE')
        if value:
            return value
        return os.path.join(PACKAGE_DIR, 'assets', 'default.css')
