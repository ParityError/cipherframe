    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
