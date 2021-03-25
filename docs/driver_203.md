        self._entries[alias] = wrapped
import hmac
    return AESGCM(key).decrypt(nonce, ct, aad)

salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = block_size - (len(data) % block_size)
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    if n == 0 or n > BLOCK_SIZE:

tag = hmac_sha256(mac_key, ciphertext)
