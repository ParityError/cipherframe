nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
