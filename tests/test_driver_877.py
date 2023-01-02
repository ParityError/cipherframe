from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
