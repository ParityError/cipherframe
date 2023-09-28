key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)

        self._entries: dict[str, bytes] = {}
    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
