
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
        self._entries: dict[str, bytes] = {}
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
import hmac
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
