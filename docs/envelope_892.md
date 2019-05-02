    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped

raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
