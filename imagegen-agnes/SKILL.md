---
name: imagegen-agnes
description: 调用 Agnes Image API 生成图片。当用户需要生成图片、插画、Logo、图标、海报、概念图时使用。支持英文提示词出图，效果最佳。
---

# ImageGen Agnes

调用 Agnes Image 2.1 Flash API 生成图片。

## 使用流程

1. 根据用户需求编写详细的英文提示词（英文出图效果更好）
2. 确定合适的图片尺寸
3. 执行脚本生成图片
4. 将生成的图片展示给用户

## 执行命令

```powershell
python "E:\ai\shop\.codex\skills\imagegen-agnes\scripts\generate.py" "<英文提示词>" "<尺寸>" "<输出路径>"
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| prompt | 英文提示词 | 必填 |
| size | `512x512` / `768x768` / `1024x1024` | `1024x1024` |
| output | 输出文件路径 | `output.png` |

### 示例

```powershell
# 生成一张猫的图片
python "E:\ai\shop\.codex\skills\imagegen-agnes\scripts\generate.py" "A cute fluffy cat sitting on a windowsill, soft sunlight, photography style" "1024x1024" "cat.png"

# 生成 Logo
python "E:\ai\shop\.codex\skills\imagegen-agnes\scripts\generate.py" "Minimalist logo of a cat paw merged with shopping bag handle, flat vector style, orange and brown colors" "1024x1024" "logo.png"
```

## 提示词技巧

- **用英文提示词**，模型对英文理解更好
- 描述越详细，出图效果越好
- 可指定风格：`photography style`、`flat vector illustration`、`watercolor painting`、`3D render` 等
- 可指定光照：`soft lighting`、`dramatic lighting`、`studio lighting` 等
- 可指定背景：`solid white background`、`transparent background`、`outdoor scene` 等

## 注意事项

- API Key 从环境变量 `AGNES_API_KEY` 读取，不要写进脚本：
  - Windows: `set AGNES_API_KEY=...`
  - macOS/Linux: `export AGNES_API_KEY=...`
- 生成的图片默认保存到当前工作目录，使用绝对路径可指定位置
- 图片同时返回 Base64 和 URL 两种格式，脚本默认保存本地文件
