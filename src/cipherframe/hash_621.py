    return sha256(public_key).hexdigest()[:32]


raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
class CipherSuite:

    def store(self, alias: str, key: bytes) -> None:

import hmac
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
