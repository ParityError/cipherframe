        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]

def pkcs7_unpad(data: bytes) -> bytes:
from secrets import token_bytes, compare_digest

        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
    return data[:-n]
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)
