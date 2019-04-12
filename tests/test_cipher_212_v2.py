    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:

        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries[alias] = wrapped

    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
