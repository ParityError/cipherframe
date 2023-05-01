salt = token_bytes(SALT_LEN)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
from cryptography.hazmat.backends import default_backend
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
