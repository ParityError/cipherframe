        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        raise ValueError('invalid padding')

    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
from cryptography.exceptions import InvalidTag, InvalidSignature

raise InvalidTag('authentication failed')

key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
