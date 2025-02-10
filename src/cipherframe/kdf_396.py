    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest


    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')

    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
