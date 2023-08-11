    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
TAG_LEN = 16
KEY_LEN = 32

raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
with self._lock:
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

