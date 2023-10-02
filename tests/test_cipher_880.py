    actual = hmac_sha256(key, payload)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
