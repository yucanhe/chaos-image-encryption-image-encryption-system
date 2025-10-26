import numpy as np
import cv2
from typing import Tuple, List, Optional
import matplotlib.pyplot as plt
import logging
import time
from pathlib import Path


class ImageUtils:
    """图像处理工具类 - 优化版本"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    
    def load_image(self, image_path: str) -> np.ndarray:
        """加载图像 - 增强版本"""
        try:
            # 检查文件是否存在
            if not Path(image_path).exists():
                raise FileNotFoundError(f"图像文件不存在: {image_path}")
            
            # 检查文件格式
            file_ext = Path(image_path).suffix.lower()
            if file_ext not in self.supported_formats:
                self.logger.warning(f"不支持的图像格式: {file_ext}")
            
            # 加载图像
            image = cv2.imread(image_path, cv2.IMREAD_COLOR)
            if image is None:
                raise ValueError(f"无法加载图像: {image_path}")
            
            # 转换为RGB格式
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            self.logger.info(f"成功加载图像: {image_path}, 尺寸: {rgb_image.shape}")
            return rgb_image
            
        except Exception as e:
            self.logger.error(f"加载图像失败: {e}")
            raise

    def save_image(self, image: np.ndarray, output_path: str, quality: int = 95):
        """保存图像 - 增强版本"""
        try:
            # 创建输出目录
            output_dir = Path(output_path).parent
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # 转换颜色格式
            image_bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            # 根据文件扩展名选择保存参数
            file_ext = Path(output_path).suffix.lower()
            if file_ext in ['.jpg', '.jpeg']:
                cv2.imwrite(output_path, image_bgr, [cv2.IMWRITE_JPEG_QUALITY, quality])
            elif file_ext == '.png':
                cv2.imwrite(output_path, image_bgr, [cv2.IMWRITE_PNG_COMPRESSION, 9])
            else:
                cv2.imwrite(output_path, image_bgr)
            
            self.logger.info(f"成功保存图像: {output_path}")
            
        except Exception as e:
            self.logger.error(f"保存图像失败: {e}")
            raise

    @staticmethod
    def split_into_blocks(image: np.ndarray, block_size: int = 128) -> List[np.ndarray]:
        """将图像分割成块"""
        h, w = image.shape[:2]
        blocks = []
        positions = []

        for i in range(0, h, block_size):
            for j in range(0, w, block_size):
                block = image[i:i + block_size, j:j + block_size]
                if block.shape[0] > 0 and block.shape[1] > 0:
                    blocks.append(block)
                    positions.append((i, j))

        return blocks, positions

    @staticmethod
    def merge_blocks(blocks: List[np.ndarray], positions: List[Tuple[int, int]],
                     original_shape: Tuple[int, int]) -> np.ndarray:
        """合并块为完整图像"""
        image = np.zeros(original_shape, dtype=blocks[0].dtype)
        for block, (i, j) in zip(blocks, positions):
            h, w = block.shape[:2]
            image[i:i + h, j:j + w] = block
        return image

    def calculate_viw(self, block: np.ndarray) -> float:
        """计算视觉重要性权重 - 增强版本"""
        try:
            if len(block.shape) == 3:
                gray = cv2.cvtColor(block, cv2.COLOR_RGB2GRAY)
            else:
                gray = block

            # 多种特征提取
            features = self._extract_visual_features(gray)
            
            # 综合计算VIW
            viw = self._compute_viw_score(features)
            
            return max(0.0, min(1.0, viw))  # 限制在[0,1]范围内
            
        except Exception as e:
            self.logger.warning(f"VIW计算失败: {e}")
            return 0.5  # 默认中等重要性
    
    def _extract_visual_features(self, gray_block: np.ndarray) -> dict:
        """提取视觉特征"""
        features = {}
        
        # 1. 边缘特征
        sobel_x = cv2.Sobel(gray_block, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray_block, cv2.CV_64F, 0, 1, ksize=3)
        gradient_magnitude = np.sqrt(sobel_x ** 2 + sobel_y ** 2)
        
        features['edge_strength'] = np.sum(gradient_magnitude)
        features['edge_density'] = np.sum(gradient_magnitude > 10) / gradient_magnitude.size
        
        # 2. 纹理特征
        features['texture_variance'] = np.var(gray_block)
        features['texture_entropy'] = self._calculate_entropy(gray_block)
        
        # 3. 对比度特征
        features['contrast'] = np.std(gray_block)
        
        # 4. 亮度特征
        features['brightness'] = np.mean(gray_block)
        features['brightness_variance'] = np.var(gray_block)
        
        return features
    
    def _calculate_entropy(self, image: np.ndarray) -> float:
        """计算图像熵"""
        hist, _ = np.histogram(image.flatten(), bins=256, range=[0, 256])
        hist = hist / hist.sum()
        hist = hist[hist > 0]  # 移除零值
        entropy = -np.sum(hist * np.log2(hist))
        return entropy
    
    def _compute_viw_score(self, features: dict) -> float:
        """计算VIW分数"""
        # 权重配置
        weights = {
            'edge_strength': 0.3,
            'edge_density': 0.2,
            'texture_variance': 0.15,
            'texture_entropy': 0.15,
            'contrast': 0.1,
            'brightness_variance': 0.1
        }
        
        # 归一化特征值
        normalized_features = {}
        for key, value in features.items():
            if key in ['edge_strength', 'texture_variance', 'contrast', 'brightness_variance']:
                # 这些特征值越大越好
                normalized_features[key] = min(1.0, value / 1000)  # 简单归一化
            elif key == 'edge_density':
                normalized_features[key] = value  # 已经在[0,1]范围内
            elif key == 'texture_entropy':
                normalized_features[key] = value / 8.0  # 最大熵为8
            elif key == 'brightness':
                # 亮度适中最好
                normalized_features[key] = 1.0 - abs(value - 128) / 128
        
        # 加权求和
        viw_score = sum(weights[key] * normalized_features.get(key, 0) 
                       for key in weights.keys())
        
        return viw_score

    @staticmethod
    def visualize_blocks(blocks: List[np.ndarray], viw_scores: List[float]):
        """可视化分块和VIW分数"""
        fig, axes = plt.subplots(2, 4, figsize=(12, 6))
        axes = axes.flatten()

        for i, (block, viw) in enumerate(zip(blocks[:8], viw_scores[:8])):
            axes[i].imshow(block)
            axes[i].set_title(f'VIW: {viw:.3f}')
            axes[i].axis('off')

        plt.tight_layout()
        plt.show()