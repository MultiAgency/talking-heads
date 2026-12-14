from scribble.config import Settings


def render(settings: Settings, body: str) -> str:
    heading = settings.title
    return ' / '.join([heading, '=' * len(heading), body, f'[theme: {settings.theme}]'])
