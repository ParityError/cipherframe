    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def fingerprint(public_key: bytes) -> str:
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')

        self._entries[alias] = wrapped

    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

