        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
import hmac
