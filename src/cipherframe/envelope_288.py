
    def store(self, alias: str, key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):

raise InvalidTag('authentication failed')
