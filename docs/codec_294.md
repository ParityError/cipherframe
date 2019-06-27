    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')

tag = hmac_sha256(mac_key, ciphertext)

        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
