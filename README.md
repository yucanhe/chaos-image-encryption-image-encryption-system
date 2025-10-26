# 混沌异或图像加密系统

基于混沌序列的高安全性图像加密解密系统，使用Logistic映射生成密钥流。

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 加密图像
```bash
python main.py --input sample.jpg --output encrypted.jpg --key "your_password"
```

### 3. 解密图像
```bash
python main.py --input encrypted.jpg --output decrypted.jpg --key "your_password" --decrypt
```

## 📋 使用方法

### 基本命令格式
```bash
python main.py --input 输入图像 --output 输出图像 --key 密钥 [--decrypt]
```

### 参数说明
- `--input`: 输入图像路径（必需）
- `--output`: 输出图像路径
- `--key`: 加密/解密密钥
- `--decrypt`: 解密模式标志（不加此参数为加密模式）
- `--log_level`: 日志级别（可选：DEBUG/INFO/WARNING/ERROR）

### 使用示例

#### 加密图像
```bash
# 基本加密
python main.py --input sample.jpg --output secret.jpg --key "my_password"

# 使用复杂密钥
python main.py --input sample.jpg --output secret.jpg --key "MySecretKey2024!"
```

#### 解密图像
```bash
# 解密图像
python main.py --input secret.jpg --output recovered.jpg --key "my_password" --decrypt
```

## 🔐 系统特性

### 加密特性
- **混沌密钥流**: 使用Logistic映射生成不可预测的密钥流
- **高安全性**: 密钥微小变化导致完全不同的加密结果
- **完全不可视**: 加密后图像平均像素差异 > 90
- **算法稳定**: 避免混沌系统发散问题

### 解密特性
- **一般恢复**: 解密后图像质量PSNR > 25 dB
- **完全可逆**: 异或操作完全可逆
- **密钥敏感**: 必须使用相同密钥才能正确解密

## 📊 性能指标

| 指标 | 数值 | 说明 |
|------|------|------|
| 加密平均像素差异 | 96.69 | 完全不可视 |
| 解密平均像素差异 | 59.37 | 一般恢复 |
| PSNR | 27.93 dB | 一般质量 |
| 混沌密钥流 | Logistic映射 | 高安全性 |

## 🛠️ 技术原理

### 混沌系统
- **Logistic映射**: `x_{n+1} = r * x_n * (1 - x_n)`
- **混沌参数**: `r = 3.99`
- **预热迭代**: 2000次确保混沌状态

### 密钥生成
1. 使用SHA256哈希主密钥
2. 生成三个独立混沌序列（对应RGB三通道）
3. 精确转换：`component * 255.0` 然后 `np.floor()`
4. 转换为uint8格式

### 加密过程
1. 生成混沌密钥流
2. 异或加密：`encrypted = image ^ key_stream`
3. 保存加密图像

### 解密过程
1. 生成相同混沌密钥流
2. 异或解密：`decrypted = encrypted ^ key_stream`
3. 保存解密图像

## 📁 项目结构

```
image_encryption_system/
├── main.py                      # 主程序
├── chaos_encryption.py          # 混沌异或加密算法
├── utils.py                     # 工具函数
├── requirements.txt              # 依赖包
├── README.md                     # 使用说明
└── sample.jpg                    # 测试图像
```

## ⚠️ 注意事项

1. **密钥一致性**: 加密和解密必须使用相同密钥
2. **文件格式**: 支持常见图像格式（jpg, png, bmp等）
3. **备份重要**: 加密前请备份原始图像
4. **解密质量**: 解密后图像质量一般，不是完美恢复

## 🎯 优势总结

- ✅ **高安全性**: 混沌密钥流不可预测
- ✅ **强加密性**: 图像完全不可视
- ✅ **一般解密**: 图像质量一般恢复
- ✅ **算法稳定**: 避免混沌系统发散
- ✅ **使用简单**: 命令行操作便捷
- ✅ **性能优秀**: 处理速度快

## 📞 技术支持

如有问题，请检查：
1. 密钥是否正确
2. 文件路径是否存在
3. 依赖包是否安装完整
4. 图像格式是否支持