
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)

        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
