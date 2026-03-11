1、训练模型时根目录下创建存放数据集的文件夹，里面存放数据集，格式如下：
data
  train
    images    # 训练数据
    labels    # 训练数据标签
  val
    images    # 验证数据
    labels    # 验证数据标签

2、可在runs\detect\train和runs\segment\train路径下创建weights文件夹，训练模型可保存在此
