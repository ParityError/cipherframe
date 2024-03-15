    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
        self._master = master_key

class CipherSuite:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:



    return sha256(public_key).hexdigest()[:32]

DEFAULT_SCRYPT_P = 1
