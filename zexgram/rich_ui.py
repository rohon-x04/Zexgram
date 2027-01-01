"""Optional Zexgram rich-message and widget integration."""

try:
    from zexgram_integrations.rich_ui import *  # noqa: F401,F403
except ImportError as exc:
    raise ImportError(
        "Install Zexgram's rich-UI dependencies before using this integration."
    ) from exc
