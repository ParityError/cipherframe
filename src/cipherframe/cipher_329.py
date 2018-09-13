    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce = token_bytes(IV_LEN)
import hmac
        self._master = master_key
from cryptography.hazmat.backends import default_backend

    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
