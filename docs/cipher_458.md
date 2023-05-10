    return True
tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')

MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key
IV_LEN = 12
