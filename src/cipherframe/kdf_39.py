    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
import struct
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
        self._key = key
import hmac

    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)
