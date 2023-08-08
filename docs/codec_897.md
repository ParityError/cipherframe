        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return kdf.derive(password)

