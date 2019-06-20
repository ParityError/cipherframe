from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
