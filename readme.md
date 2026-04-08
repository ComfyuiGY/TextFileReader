ComfyUI 随机文本文件读取器 - 使用说明文档
📋 目录
插件简介

安装方法

节点说明

使用教程

常见问题

高级技巧

插件简介
ComfyUI 随机文本文件读取器是一个功能强大的文本文件管理插件，支持从指定文件夹中读取文本文件，并提供多种读取模式，方便在 ComfyUI 工作流中管理和使用提示词、脚本、配置等文本内容。

✨ 主要特性
📁 多格式支持：支持 .txt、.md、.json、.csv 等文本格式

🔄 多种读取模式：顺序、随机、固定、索引四种读取方式

📚 批量读取：一次性读取多个文件并合并

🔍 文件夹扫描：快速查看文件夹中的所有文件

🛠️ 自动管理：自动创建文件夹和示例文件

📊 实时状态：显示当前读取的文件名、索引、大小等信息

安装方法
方法一：手动安装
下载插件文件到 ComfyUI 的 custom_nodes 目录

确保文件结构如下：

text
ComfyUI/
├── custom_nodes/
│   └── comfyui-text-reader/
│       ├── __init__.py
│       └── nodes.py
└── models/
    └── text/          # 默认文本文件存放目录
方法二：Git 克隆
bash
cd ComfyUI/custom_nodes
git clone https://github.com/your-repo/comfyui-text-reader.git
重启 ComfyUI
安装完成后，重启 ComfyUI 即可在节点菜单中看到新节点。

节点说明
1. 📄 文本文件读取器 (TextFileReader)
功能：单文件读取，支持四种读取模式

输入参数
参数	类型	默认值	说明
读取模式	下拉菜单	顺序读取	选择读取方式
文件夹路径	文本	models/text	文本文件存放路径
文件扩展名	文本	.txt,.md,.json	支持的文件格式
固定文件名	文本	(空)	固定模式时指定的文件名
索引	整数	0	索引模式时的文件索引
自动刷新	布尔	False	每次执行时重新扫描文件夹
包含子文件夹	布尔	False	是否扫描子文件夹
创建文件夹	布尔	True	自动创建不存在的文件夹
输出端口
端口名	类型	说明
文本内容	STRING	读取的文件内容
文件名	STRING	当前文件名
当前索引	INT	文件在列表中的索引
状态信息	STRING	详细的运行状态信息
读取模式详解
1. 顺序读取 🔄

循环读取文件夹中的所有文件

每次执行自动切换到下一个文件

到达末尾后重新从第一个开始

适用场景：批量生成，每张图用不同的提示词

2. 随机读取 🎲

每次随机选择一个文件

完全随机，不重复保证

适用场景：随机提示词生成，创意探索

3. 固定读取 📌

始终读取指定的文件

通过"固定文件名"参数指定

留空则使用第一个文件

适用场景：固定提示词，基准测试

4. 索引读取 🔢

根据索引值读取指定位置的文件

索引从0开始

适用场景：按计划使用特定提示词

2. 📚 批量文本读取器 (TextBatchReader)
功能：一次性读取多个文本文件并合并

输入参数
参数	类型	默认值	说明
文件夹路径	文本	models/text	文本文件存放路径
读取数量	整数	5	要读取的文件数量
读取方式	下拉菜单	顺序	选择批量读取方式
文件扩展名	文本	.txt,.md,.json	支持的文件格式
起始索引	整数	0	索引范围模式的起始索引
结束索引	整数	10	索引范围模式的结束索引
包含子文件夹	布尔	False	是否扫描子文件夹
分隔符	文本	\n---\n	文件内容间的分隔符
创建文件夹	布尔	True	自动创建不存在的文件夹
输出端口
端口名	类型	说明
合并文本	STRING	合并后的所有文件内容
文件数量	INT	实际读取的文件数量
状态信息	STRING	详细的运行状态信息
批量读取方式
1. 顺序 📖

从第一个文件开始读取

读取指定数量的文件

示例：读取5个文件 → file1, file2, file3, file4, file5

2. 随机 🎲

随机选择指定数量的文件

不会重复选择同一文件

示例：读取5个文件 → file3, file1, file5, file2, file4

3. 索引范围 🔢

读取指定索引范围内的文件

包含起始和结束索引

示例：索引2-5 → file3, file4, file5, file6

3. 🔍 文件夹文本扫描器 (TextFolderScanner)
功能：扫描并列出文件夹中的所有文本文件

输入参数
参数	类型	默认值	说明
文件夹路径	文本	models/text	要扫描的文件夹路径
文件扩展名	文本	.txt,.md,.json,.csv	要扫描的文件扩展名
包含子文件夹	布尔	True	是否扫描子文件夹
显示完整路径	布尔	False	显示完整路径或仅文件名
关键词过滤	文本	(空)	只显示包含关键词的文件
创建文件夹	布尔	True	自动创建不存在的文件夹
输出端口
端口名	类型	说明
文件列表	STRING	换行分隔的文件列表
文件数量	INT	找到的文件总数
详细信息	STRING	统计信息（大小、数量等）
使用教程
基础教程 1：顺序读取提示词
场景：批量生成10张图片，每张使用不同的提示词

准备文件

text
models/text/
├── prompt_01.txt  (内容：一只可爱的猫咪)
├── prompt_02.txt  (内容：美丽的风景画)
├── prompt_03.txt  (内容：科幻城市)
└── ...
创建工作流

text
TextFileReader (顺序读取) → 文本内容 → CLIP Text Encode → KSampler → VAEDecoder → SaveImage
设置参数

读取模式：顺序读取

文件夹路径：models/text

文件扩展名：.txt

执行

第一次执行：读取 prompt_01.txt

第二次执行：读取 prompt_02.txt

第三次执行：读取 prompt_03.txt

...

基础教程 2：随机读取创意提示词
场景：随机生成创意图片

准备文件

text
models/text/creative/
├── surreal.txt     (超现实主义风格)
├── abstract.txt    (抽象艺术)
├── fantasy.txt     (奇幻风格)
└── cyberpunk.txt   (赛博朋克)
节点设置

text
TextFileReader (随机读取)
- 读取模式：随机读取
- 文件夹路径：models/text/creative
- 文件扩展名：.txt
每次执行都会随机选择不同的提示词

基础教程 3：固定读取核心提示词
场景：保持基础提示词不变，测试不同参数

准备工作

text
models/text/base/
└── core_prompt.txt  (内容：高质量照片，8k分辨率，专业摄影)
节点设置

text
TextFileReader (固定读取)
- 读取模式：固定读取
- 固定文件名：core_prompt.txt
- 文件夹路径：models/text/base
每次执行都使用相同的核心提示词

进阶教程：批量读取与参数组合
场景：同时使用多个提示词文件，组合生成

准备多个主题文件夹

text
models/text/
├── style/
│   ├── realistic.txt
│   ├── anime.txt
│   └── painterly.txt
├── subject/
│   ├── cat.txt
│   ├── dog.txt
│   └── bird.txt
└── environment/
    ├── indoor.txt
    ├── outdoor.txt
    └── studio.txt
创建工作流

text
TextBatchReader (风格) → 风格文本 ─┐
TextBatchReader (主体) → 主体文本 ─┼→ 文本合并 → CLIP Text Encode → ...
TextBatchReader (环境) → 环境文本 ─┘
随机组合

每个读取器都设置为"随机"模式

每次生成都会随机组合不同风格的提示词

进阶教程：配合循环节点批量生成
场景：批量生成100张图，自动使用所有提示词

使用循环节点

text
Loop (索引0-99) → 索引 → TextFileReader (索引读取) → KSampler → SaveImage
效果

自动遍历所有提示词文件

超出文件数量时重复使用（取决于循环逻辑）