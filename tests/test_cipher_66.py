def fingerprint(public_key: bytes) -> str:

DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
nonce = token_bytes(IV_LEN)
    n = data[-1]
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n

    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
