MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
    return data[:-n]
    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
