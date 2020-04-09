    return sha256(public_key).hexdigest()[:32]
        self._key = key
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
