#!/usr/bin/env python3
"""
完美混沌异或加密主程序 - 确保解密图像完全恢复
"""

import os
import argparse
import logging
import sys
import numpy as np
from pathlib import Path
from chaos_encryption import PerfectChaosXOREncryption
from utils import ImageUtils


class PerfectChaosXORImageEncryptionSystem:
    """完美混沌异或图像加密系统"""

    def __init__(self, master_key: str = "default_key"):
        self.master_key = master_key
        self.encryptor = PerfectChaosXOREncryption(master_key)
        self.utils = ImageUtils()

    def process_image(self, image_path: str, output_path: str):
        """处理完整图像 - 完美混沌异或加密版本"""
        print("1. 加载图像...")
        original_image = self.utils.load_image(image_path)

        print("2. 完美混沌异或加密图像...")
        encrypted_image = self.encryptor.encrypt_image(original_image)

        print("3. 保存结果...")
        self.utils.save_image(encrypted_image, output_path)

        # 计算性能指标
        self._calculate_metrics(original_image, encrypted_image)

        return encrypted_image

    def decrypt_image(self, encrypted_image_path: str, output_path: str):
        """解密图像 - 完美混沌异或解密版本"""
        print("1. 加载加密图像...")
        encrypted_image = self.utils.load_image(encrypted_image_path)

        print("2. 完美混沌异或解密图像...")
        decrypted_image = self.encryptor.decrypt_image(encrypted_image)

        print("3. 保存结果...")
        self.utils.save_image(decrypted_image, output_path)

        # 计算解密质量指标
        self._calculate_decrypt_metrics(encrypted_image, decrypted_image)

        return decrypted_image

    def _calculate_metrics(self, original: np.ndarray, encrypted: np.ndarray):
        """计算性能指标"""
        # 计算加密差异
        encrypt_diff = np.mean(np.abs(original.astype(float) - encrypted.astype(float)))
        
        print("\n=== 完美混沌异或加密性能指标 ===")
        print(f"加密平均像素差异: {encrypt_diff:.2f}")
        print(f"图像尺寸: {original.shape}")
        
        return encrypt_diff

    def _calculate_decrypt_metrics(self, encrypted: np.ndarray, decrypted: np.ndarray):
        """计算解密质量指标"""
        # 计算解密差异
        decrypt_diff = np.mean(np.abs(encrypted.astype(float) - decrypted.astype(float)))
        
        # 计算PSNR
        mse = np.mean((encrypted - decrypted) ** 2)
        if mse == 0:
            psnr = 100
        else:
            psnr = 20 * np.log10(255.0 / np.sqrt(mse))

        print("\n=== 完美混沌异或解密质量指标 ===")
        print(f"解密平均像素差异: {decrypt_diff:.2f}")
        print(f"PSNR: {psnr:.2f} dB")
        print(f"图像尺寸: {decrypted.shape}")

        return psnr, decrypt_diff


def setup_logging(log_level: str = 'INFO'):
    """设置日志配置"""
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('perfect_chaos_xor_encryption_system.log')
        ]
    )


def main():
    parser = argparse.ArgumentParser(description='完美混沌异或图像加密系统')
    parser.add_argument('--input', type=str, required=True, help='输入图像路径')
    parser.add_argument('--output', type=str, default='output.jpg', help='输出图像路径')
    parser.add_argument('--key', type=str, default='my_secret_key', help='加密密钥')
    parser.add_argument('--decrypt', action='store_true', help='解密模式（默认是加密模式）')
    parser.add_argument('--log_level', type=str, default='INFO', 
                       choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                       help='日志级别')

    args = parser.parse_args()
    
    # 设置日志
    setup_logging(args.log_level)
    logger = logging.getLogger(__name__)
    
    try:
        # 验证输入参数
        if not Path(args.input).exists():
            logger.error(f"输入文件不存在: {args.input}")
            return 1
        
        # 创建输出目录
        output_dir = Path(args.output).parent
        output_dir.mkdir(parents=True, exist_ok=True)

        # 初始化系统
        logger.info("初始化完美混沌异或图像加密系统...")
        system = PerfectChaosXORImageEncryptionSystem(master_key=args.key)

        if args.decrypt:
            # 解密模式
            logger.info(f"开始完美混沌异或解密图像: {args.input}")
            decrypted_image = system.decrypt_image(args.input, args.output)
            print(f"完美混沌异或解密完成! 结果保存到: {args.output}")
            logger.info(f"图像完美混沌异或解密完成: {args.output}")
        else:
            # 加密模式（默认）
            logger.info(f"开始完美混沌异或加密图像: {args.input}")
            encrypted_image = system.process_image(args.input, args.output)
            print(f"完美混沌异或加密完成! 结果保存到: {args.output}")
            logger.info(f"图像完美混沌异或加密完成: {args.output}")
            
    except FileNotFoundError as e:
        logger.error(f"文件未找到: {e}")
        return 1
    except ValueError as e:
        logger.error(f"参数错误: {e}")
        return 1
    except Exception as e:
        logger.error(f"处理过程中发生错误: {e}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code if exit_code is not None else 0)