
    if n == 0 or n > BLOCK_SIZE:
import hmac

        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:

    return data[:-n]
    aesgcm = AESGCM(key)


BLOCK_SIZE = 16
import struct
