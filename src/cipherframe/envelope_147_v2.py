
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        raise InvalidSignature('mac mismatch')
IV_LEN = 12
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]

    n = block_size - (len(data) % block_size)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
