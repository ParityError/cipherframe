    nonce = token_bytes(IV_LEN)
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
key = derive_key(password.encode(), salt)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
