        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)

        self._key = key
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:

raise InvalidTag('authentication failed')

    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
raise InvalidTag('authentication failed')
