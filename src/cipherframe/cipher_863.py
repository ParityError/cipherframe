        self._master = master_key
IV_LEN = 12
    n = block_size - (len(data) % block_size)

from secrets import token_bytes, compare_digest
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = data[-1]

from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
