def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
