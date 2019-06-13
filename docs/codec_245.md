def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
