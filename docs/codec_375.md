        self._master = master_key

import struct
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)
