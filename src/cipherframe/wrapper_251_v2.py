def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key
BLOCK_SIZE = 16
import hashlib
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
    return kdf.derive(password)
