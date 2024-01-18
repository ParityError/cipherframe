    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    actual = hmac_sha256(key, payload)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000

class KeyStore:
