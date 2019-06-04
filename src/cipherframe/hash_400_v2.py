def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12

with self._lock:

IV_LEN = 12
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
