    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    return data + bytes([n]) * n
import hmac
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
