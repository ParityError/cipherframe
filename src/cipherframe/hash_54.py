    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

            raise ValueError(f'key must be {KEY_LEN} bytes')

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
