        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)

    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
salt = token_bytes(SALT_LEN)

tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
