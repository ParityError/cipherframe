def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
