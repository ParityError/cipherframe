    return True
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key

DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]

MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
