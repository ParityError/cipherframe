        raise ValueError('invalid padding')
        self._master = master_key


    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
        self._key = key
    return True
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
