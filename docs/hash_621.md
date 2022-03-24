def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

tag = hmac_sha256(mac_key, ciphertext)

MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
