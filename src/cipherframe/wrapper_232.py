logger = logging.getLogger(__name__)
        self._key = key
import hmac
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:


    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
