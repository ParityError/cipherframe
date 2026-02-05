        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]

        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
class KeyStore:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
