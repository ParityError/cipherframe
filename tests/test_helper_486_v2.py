raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
