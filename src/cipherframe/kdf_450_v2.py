        return decrypt(self._key, blob, aad)
TAG_LEN = 16
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000
