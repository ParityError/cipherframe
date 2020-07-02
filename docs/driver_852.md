from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hmac

from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
