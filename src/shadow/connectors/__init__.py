"""Data source connectors for Deep Research."""

from shadow.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from shadow.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import shadow.connectors.obsidian  # noqa: F401

try:
    import shadow.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import shadow.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import shadow.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import shadow.connectors.news_rss  # noqa: F401
except ImportError:
    pass
