    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
    n = data[-1]
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
    return True
        return decrypt(self._master, wrapped, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
