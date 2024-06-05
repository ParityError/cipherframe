DEFAULT_SCRYPT_R = 8
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
def fingerprint(public_key: bytes) -> str:
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
