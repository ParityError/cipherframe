        wrapped = self._entries[alias]
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
    return compare_digest(a, b)
