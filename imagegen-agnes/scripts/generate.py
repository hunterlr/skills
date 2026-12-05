import requests
import json
import sys
import os
import base64

# ========== 配置区域 ==========
# 注意：不要把 key 写死在这里。这个文件历史上提交过明文 key；
# 如果那份代码推送过，请到服务商后台吊销重发——改代码不等于吊销。
API_KEY = os.environ.get("AGNES_API_KEY", "").strip()
if not API_KEY:
    sys.exit("AGNES_API_KEY is not set. Export it before running, e.g. "
             "set AGNES_API_KEY=... on Windows or export AGNES_API_KEY=... on macOS/Linux.")
BASE_URL = "https://apihub.agnes-ai.com/v1/images/generations"
MODEL_NAME = "agnes-image-2.1-flash"
# ================================================

def generate_image(prompt, size="1024x1024", output_filename="output.png"):
    """
    调用 Agnes Image API 生成图片
    
    Args:
        prompt: 图片生成提示词（英文出图效果更好）
        size: 图片尺寸，可选: 512x512, 768x768, 1024x1024
        output_filename: 保存的文件路径
    
    Returns:
        dict: {"file": 本地路径, "url": 图片URL}
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "size": size,
        "return_base64": True
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    print(f"[INFO] 正在生成图片...")
    print(f"[INFO] 提示词: {prompt[:80]}...")
    print(f"[INFO] 尺寸: {size}")

    try:
        response = requests.post(BASE_URL, json=payload, headers=headers, timeout=120)
        response.raise_for_status()

        result = response.json()
        b64_data = result["data"][0]["b64_json"]
        image_url = result["data"][0].get("url", "")

        # 确保输出目录存在
        output_dir = os.path.dirname(output_filename)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)

        # 保存图片
        with open(output_filename, "wb") as f:
            f.write(base64.b64decode(b64_data))

        file_size = os.path.getsize(output_filename)
        print(f"[OK] 图片已保存: {output_filename} ({file_size / 1024:.1f} KB)")
        if image_url:
            print(f"[OK] 图片 URL: {image_url}")

        return {"file": output_filename, "url": image_url}

    except requests.exceptions.HTTPError as e:
        error_body = e.response.text if e.response else str(e)
        print(f"[FAIL] HTTP 错误: {e.response.status_code if e.response else 'N/A'}")
        print(f"[FAIL] {error_body}")
        return None
    except Exception as e:
        print(f"[FAIL] 生成失败: {str(e)}")
        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python generate.py \"提示词\" [尺寸] [输出路径]")
        print("示例: python generate.py \"A cute cat\" 1024x1024 cat.png")
        sys.exit(1)

    prompt = sys.argv[1]
    size = sys.argv[2] if len(sys.argv) > 2 else "1024x1024"
    output = sys.argv[3] if len(sys.argv) > 3 else "output.png"

    result = generate_image(prompt, size, output)
    sys.exit(0 if result else 1)
