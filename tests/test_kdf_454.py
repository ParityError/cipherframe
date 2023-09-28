TAG_LEN = 16
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:

    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
with self._lock:
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
