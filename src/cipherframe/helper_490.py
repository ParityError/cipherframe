        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

MIN_PBKDF2_ITERATIONS = 480_000
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
