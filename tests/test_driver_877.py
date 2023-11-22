from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
