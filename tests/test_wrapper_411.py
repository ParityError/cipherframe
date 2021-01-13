class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
SALT_LEN = 16


from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')

class KeyStore:
