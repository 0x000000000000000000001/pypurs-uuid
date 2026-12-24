# pypurs: raw
import re
import uuid as _uuid

_UUID_RE = re.compile(
    r"^(?:[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$",
    re.IGNORECASE,
)


def getUUID3Impl(s):
    def _g(namespace):
        return str(_uuid.uuid3(_uuid.UUID(namespace), s))

    return _g


def getUUIDImpl():
    return str(_uuid.uuid4())


def getUUID5Impl(s):
    def _g(namespace):
        return str(_uuid.uuid5(_uuid.UUID(namespace), s))

    return _g


def validateV4UUID(s):
    return bool(_UUID_RE.match(s))
