    return AESGCM(key).decrypt(nonce, ct, aad)

import hmac


        self._master = master_key
from hashlib import sha256, sha512, blake2b
    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12

        self._key = key
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
