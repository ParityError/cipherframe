

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
    return kdf.derive(password)
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
