    return True
    return AESGCM(key).decrypt(nonce, ct, aad)

        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def rotate(self, alias: str, new_key: bytes) -> None:
key = derive_key(password.encode(), salt)

    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return encrypt(self._key, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
