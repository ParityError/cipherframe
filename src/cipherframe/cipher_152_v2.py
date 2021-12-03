    nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
