import torch
import torch.nn as nn


class CNN(nn.Module):
    """LeNet 风格的图像分类 CNN（简化版，非原版 LeNet-5）。

    输入 [B, C, H, W]，H/W 至少为 4；输出 [B, num_classes] logits。
    卷积提取局部特征，池化缩小空间尺寸，全局平均池化后进行分类。
    """

    def __init__(self, in_channels=1, num_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(in_channels, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.AdaptiveAvgPool2d(1),
        )
        self.classifier = nn.Linear(32, num_classes)

    def forward(self, x):
        x = self.features(x)  # [B, 32, 1, 1]
        return self.classifier(x.flatten(1))


if __name__ == '__main__':
    model = CNN(in_channels=1, num_classes=10)
    images = torch.randn(2, 1, 28, 28)
    print(model(images).shape)  # [2, 10]，可直接传给 CrossEntropyLoss
