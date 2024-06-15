from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
