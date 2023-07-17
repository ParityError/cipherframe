import hmac
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
