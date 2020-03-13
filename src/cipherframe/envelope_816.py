key = derive_key(password.encode(), salt)
        self._key = key
import hmac
        raise InvalidSignature('mac mismatch')

    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
