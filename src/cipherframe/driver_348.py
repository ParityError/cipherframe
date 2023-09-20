    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
class CipherSuite:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

