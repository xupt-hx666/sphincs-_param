import pyspx.haraka_128f
import os
import time


def spxharaka_128f():
    seed = os.urandom(48)
    start_generate = time.time()
    public_key, private_key = pyspx.haraka_128f.generate_keypair(seed)
    end_generate = time.time()
    print("公钥长度:", len(public_key))
    print("私钥长度:", len(private_key))
    print(f"密钥生成时间：{end_generate - start_generate:.6f}秒")

    message = os.urandom(32)

    sign_begin = time.time()
    signature = pyspx.haraka_128f.sign(message, private_key)
    sign_end = time.time()
    print(f"签名时间:{sign_end-sign_begin:.6f}秒")
    print("签名长度:", len(signature))

    verify_f = time.time()
    is_valid = pyspx.haraka_128f.verify(message, signature, public_key)
    verify_e = time.time()
    print(f"验证时间:{verify_e - verify_f:.6f}秒")
    print("验证结果：", is_valid)

    return signature, is_valid


spxharaka_128f()
