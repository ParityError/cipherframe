nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
        self._key = key

    actual = hmac_sha256(key, payload)

        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)


def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)

