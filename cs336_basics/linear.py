
from torch import nn
import torch


class Linear(nn.Module):
    def __init__(self, in_features: int, out_features: int, device=None, dtype=None):
        super().__init__() # 调用父类的构造函数

        # 定义权重参数，形状为 (out_features, in_features)，并使用指定的设备和数据类型
        self.weight = nn.Parameter(
            torch.empty((out_features, in_features), device=device, dtype=dtype)
        )
        
        var = 2.0 / (in_features + out_features)
        std = var ** 0.5

        nn.init.trunc_normal_(self.weight, mean=0.0, std=std,a=-3.0*std,b=3.0*std) # 使用截断正态分布初始化权重参数

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x 的形状为 (batch_size, in_features)，weight 的形状为 (out_features, in_features)
        # 输出的形状为 (batch_size, out_features)
        return x @ self.weight
