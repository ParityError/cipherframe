    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16

    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)

IV_LEN = 12
import hashlib
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
