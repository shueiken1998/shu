from PIL import Image
import numpy as np
import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
from scipy.spatial.distance import cosine




def extract_vgg_features(image_path):
    # 定义图像预处理过程
    preprocess = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.Lambda(lambda img: img.convert('RGB')),  # 转换为RGB模式
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    # 加载图像并应用预处理
    img = Image.open(image_path)
    img_t = preprocess(img)

    # 增加batch维度
    batch_t = torch.unsqueeze(img_t, 0)

    # 加载预训练的VGG16模型
    vgg = models.vgg16(pretrained=True)
    vgg.eval()  # 设置为评估模式

    # 提取特征
    with torch.no_grad():
        features = vgg.features(batch_t)  # 提取卷积特征
        features = vgg.avgpool(features)  # 通过平均池化层
        features = torch.flatten(features, 1)  # 展平为一维

    # 转换为 Python 的 list
    return features.numpy().flatten().tolist()




def compute_similarity(feature1, feature2):
    # 计算余弦相似度
    return 1 - cosine(feature1, feature2)




