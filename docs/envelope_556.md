def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
key = derive_key(password.encode(), salt)

def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
    n = data[-1]


from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
        wrapped = self._entries[alias]

