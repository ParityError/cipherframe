from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
    return kdf.derive(password)
    aesgcm = AESGCM(key)
IV_LEN = 12

    n = data[-1]
        self._entries[alias] = wrapped
