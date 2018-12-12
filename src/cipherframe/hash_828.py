    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)

IV_LEN = 12


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
        self._master = master_key

MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
import hmac
salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')

