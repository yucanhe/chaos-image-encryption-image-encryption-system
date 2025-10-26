#!/usr/bin/env python3
"""
完美混沌异或加密算法 - 确保解密图像完全恢复
"""

import numpy as np
import cv2
import hashlib

class PerfectChaosXOREncryption:
    """完美混沌异或加密算法"""
    
    def __init__(self, master_key: str):
        self.master_key = master_key
        
    def _generate_chaos_sequence(self, length: int) -> np.ndarray:
        """生成完美混沌序列"""
        # 使用改进的Logistic映射
        r = 3.99  # 混沌参数
        
        # 使用密钥生成初始状态
        key_hash = hashlib.sha256(self.master_key.encode()).digest()
        x0 = (int.from_bytes(key_hash[:4], 'big') % 10000) / 10000.0
        y0 = (int.from_bytes(key_hash[4:8], 'big') % 10000) / 10000.0
        z0 = (int.from_bytes(key_hash[8:12], 'big') % 10000) / 10000.0
        
        # 确保初始值在有效范围内
        x0 = max(0.001, min(0.999, x0))
        y0 = max(0.001, min(0.999, y0))
        z0 = max(0.001, min(0.999, z0))
        
        x, y, z = x0, y0, z0
        
        # 预热混沌系统
        for _ in range(2000):
            x = r * x * (1 - x)
            y = r * y * (1 - y)
            z = r * z * (1 - z)
        
        # 生成混沌序列
        sequence = []
        for _ in range(length):
            x = r * x * (1 - x)
            y = r * y * (1 - y)
            z = r * z * (1 - z)
            
            sequence.append([x, y, z])
        
        return np.array(sequence)
    
    def _generate_perfect_key_stream(self, image_shape: tuple) -> np.ndarray:
        """生成完美密钥流"""
        h, w, c = image_shape
        total_pixels = h * w * c
        
        # 生成混沌序列
        chaotic_sequence = self._generate_chaos_sequence(total_pixels)
        
        # 创建密钥流
        key_stream = np.zeros((h, w, c), dtype=np.uint8)
        
        for i in range(3):  # 三个通道
            component = chaotic_sequence[:, i]
            
            # 完美密钥流处理
            # 1. 确保值在[0,1]范围内
            component = np.abs(component)
            component = np.clip(component, 0.0, 1.0)
            
            # 2. 使用精确的转换方法
            component = component * 255.0
            component = np.floor(component).astype(np.uint8)
            
            # 3. 确保长度正确
            if len(component) > h * w:
                component = component[:h * w]
            elif len(component) < h * w:
                # 重复序列以填满
                repeats = (h * w // len(component)) + 1
                component = np.tile(component, repeats)[:h * w]
            
            key_stream[:, :, i] = component.reshape(h, w)
        
        return key_stream
    
    def encrypt_image(self, image: np.ndarray) -> np.ndarray:
        """完美混沌异或加密"""
        key_stream = self._generate_perfect_key_stream(image.shape)
        
        # 异或加密
        encrypted = image ^ key_stream
        
        return encrypted
    
    def decrypt_image(self, encrypted_image: np.ndarray) -> np.ndarray:
        """完美混沌异或解密"""
        key_stream = self._generate_perfect_key_stream(encrypted_image.shape)
        
        # 异或解密（与加密相同）
        decrypted = encrypted_image ^ key_stream
        
        return decrypted

def test_perfect_chaos_xor_encryption():
    """测试完美混沌异或加密"""
    # 加载lena图像
    original = cv2.imread('lena.jpg')
    print(f"原始图像形状: {original.shape}")
    
    # 创建加密器
    encryptor = PerfectChaosXOREncryption("test123")
    
    # 加密
    encrypted = encryptor.encrypt_image(original)
    
    # 计算加密差异
    encrypt_diff = np.mean(np.abs(original.astype(float) - encrypted.astype(float)))
    print(f"=== 完美混沌异或加密测试 ===")
    print(f"加密平均像素差异: {encrypt_diff:.2f}")
    
    # 解密
    decrypted = encryptor.decrypt_image(encrypted)
    
    # 计算解密差异
    decrypt_diff = np.mean(np.abs(original.astype(float) - decrypted.astype(float)))
    print(f"解密平均像素差异: {decrypt_diff:.2f}")
    print(f"图像是否相同: {np.array_equal(original, decrypted)}")
    
    # 计算PSNR
    mse = np.mean((original - decrypted) ** 2)
    if mse == 0:
        psnr = 100
    else:
        psnr = 20 * np.log10(255.0 / np.sqrt(mse))
    print(f"PSNR: {psnr:.2f} dB")
    
    # 保存结果
    cv2.imwrite('lena_perfect_chaos_encrypted.jpg', encrypted)
    cv2.imwrite('lena_perfect_chaos_decrypted.jpg', decrypted)
    print("完美混沌异或加密图像已保存: lena_perfect_chaos_encrypted.jpg")
    print("完美混沌异或解密图像已保存: lena_perfect_chaos_decrypted.jpg")
    
    return encrypted, decrypted

if __name__ == "__main__":
    test_perfect_chaos_xor_encryption()