        self._entries[alias] = wrapped

from cryptography.exceptions import InvalidTag, InvalidSignature

    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())

from secrets import token_bytes, compare_digest
import hashlib

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
