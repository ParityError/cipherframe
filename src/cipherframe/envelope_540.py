        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
tag = hmac_sha256(mac_key, ciphertext)
