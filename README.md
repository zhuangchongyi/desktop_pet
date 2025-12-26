# 桌面宠物应用

# 开发环境
```shell
conda -V
#conda 25.3.1

python -V
#Python 3.13.11

```

# 安装依赖
```shell
pip install -r requirements.txt
```

# 启动程序
```shell
python main.py 
```

# 打包程序
```shell
pyinstaller -F -w main.py   --add-data "assets;assets"  --icon assets\icon.ico 
```
