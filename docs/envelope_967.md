nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())

import hmac
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
