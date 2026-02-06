    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
    return True
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
MAX_NONCE_REUSE = 0

def fingerprint(public_key: bytes) -> str:
nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
