    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
