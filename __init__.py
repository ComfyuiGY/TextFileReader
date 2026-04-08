# -*- coding: utf-8 -*-
"""
ComfyUI 文本文件读取节点插件
支持顺序读取、随机读取、索引读取文本文件
"""

from .nodes import (
    TextFileReader,
    TextBatchReader,
    TextFolderScanner,
)

NODE_CLASS_MAPPINGS = {
    "TextFileReader": TextFileReader,
    "TextBatchReader": TextBatchReader,
    "TextFolderScanner": TextFolderScanner,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextFileReader": "📄 文本文件读取器",
    "TextBatchReader": "📚 批量文本读取器",
    "TextFolderScanner": "🔍 文件夹文本扫描器",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]