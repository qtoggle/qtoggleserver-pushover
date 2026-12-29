import logging

import aiohttp

from qtoggleserver.conf import settings
from qtoggleserver.core import events as core_events
from qtoggleserver.lib.template_notifications import TemplateNotificationsHandler


logger = logging.getLogger(__name__)


class PushoverEventHandler(TemplateNotificationsHandler):
    BASE_URL = "https://api.pushover.net/1"
    MESSAGES_ENDPOINT = "/messages.json"

    DISPLAY_NAME = "Pushover Notifications"
    DESCRIPTION = "Sends notifications to phones and computers through Pushover."
    PARAMS = {
        "user_keys": {
            "type": "list",
            "items": {"type": "string", "min": 1},
            "min": 1,
            "display_name": "User Keys",
            "description": "The keys of the Pushover users or groups that get the notifications.",
        },
        "api_key": {
            "min": 1,
            "display_name": "API Key",
            "description": "The API token of your Pushover application.",
            "sensitive": True,
        },
        "sound": {
            "display_name": "Sound",
            "description": "The name of a Pushover sound, such as siren. Without it, each user's own default is used.",
        },
    }

    logger = logger

    def __init__(self, *, user_keys: list[str], api_key: str, sound: str | None = None, **kwargs) -> None:
        self._user_keys: list[str] = user_keys
        self._api_key: str = api_key
        self._sound: str | None = sound

        super().__init__(**kwargs)

    async def push_message(self, event: core_events.Event, title: str, body: str | None = None, **kwargs) -> None:
        url = self.BASE_URL + self.MESSAGES_ENDPOINT
        data = {
            "title": title,
            "message": body or "&nbsp;",
            "html": 1,
            "token": self._api_key,
            "user": ",".join(self._user_keys),  # Pushover takes several keys as one field
            "timestamp": int(event.get_timestamp()),
        }
        if self._sound:
            data["sound"] = self._sound

        if settings.public_url:
            data["url"] = settings.public_url
            data["url_title"] = "Open App"

        async with aiohttp.ClientSession(raise_for_status=True) as session, session.post(url, data=data) as response:
            await response.json()

        self.debug("message pushed")
