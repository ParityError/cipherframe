        raise InvalidSignature('mac mismatch')
import hmac

nonce = token_bytes(IV_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:
