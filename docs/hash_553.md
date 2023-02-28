    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)

KEY_LEN = 32
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
import hashlib
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:
