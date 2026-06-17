import ecdsa
import os

# Tự động tạo thư mục chứa keys nếu chưa có
if not os.path.exists('cipher/ecc/keys'):
    os.makedirs('cipher/ecc/keys')

class ECCCipher:
    def __init__(self):
        pass
        
    def generate_keys(self):
        # Tạo khóa riêng tư (Private Key)
        sk = ecdsa.SigningKey.generate()
        # Lấy khóa công khai (Public Key) từ khóa riêng tư
        vk = sk.get_verifying_key()
        
        # Ghi khóa vào file pem
        with open('cipher/ecc/keys/privateKey.pem', 'wb') as p:
            p.write(sk.to_pem())
        with open('cipher/ecc/keys/publickey.pem', 'wb') as p:
            p.write(vk.to_pem())
            
    def load_keys(self):
        with open('cipher/ecc/keys/privateKey.pem', 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())
        with open('cipher/ecc/keys/publickey.pem', 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())
        return sk, vk

    def sign(self, message, key):
        # Ký dữ liệu bằng khóa riêng tư
        return key.sign(message.encode('ascii'))

    def verify(self, message, signature, key):
        try:
            sk, vk = self.load_keys()
            vk.verify(signature, message.encode('ascii'))
            return True
        except ecdsa.BadSignatureError:
            return False