
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)


        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')

    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
class CipherSuite:
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    n = block_size - (len(data) % block_size)
import hmac
