#!/usr/bin/env python3
"""
创意种子 → 海报图片生成脚本
用法：python generate-poster.py --seed "10:47，你今天唯一不用收到的时刻" --technique replacement --style "flat illustration" --output ~/Desktop/poster.png

API配置通过环境变量或 .env 文件：
- IMAGE_API_URL: 生图API地址（支持OpenAI兼容格式）
- IMAGE_API_KEY: API密钥
- IMAGE_MODEL: 模型名称（默认 gpt-image-1）
"""

import argparse
import json
import os
import sys
import base64
import requests
from pathlib import Path

def load_env():
    """从脚本同目录的.env或环境变量加载配置"""
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        for line in env_path.read_text().strip().split("\n"):
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.strip().split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

# 视觉化手法 → prompt模板
TECHNIQUES = {
    "replacement": {
        "name": "替换",
        "desc": "A的部分换成B",
        "template": "{subject_a} with {subject_b}, {relationship}, creative advertising poster",
    },
    "fusion": {
        "name": "融合",
        "desc": "A和B长成一个",
        "template": "{subject_a} fused with {subject_b} into one entity, {relationship}, creative advertising poster",
    },
    "scale": {
        "name": "尺度错位",
        "desc": "改变相对大小",
        "template": "A giant {subject_b} looming over a tiny {subject_a}, {relationship}, creative advertising poster",
    },
    "displacement": {
        "name": "环境置换",
        "desc": "东西放在不属于它的地方",
        "template": "{subject_a} placed inside {subject_b} as if it belongs there, {relationship}, creative advertising poster",
    },
    "negative_space": {
        "name": "负空间",
        "desc": "空白形状传递信息",
        "template": "The negative space between {subject_b} forms the silhouette of {subject_a}, {relationship}, creative advertising poster",
    },
    "visual_pun": {
        "name": "视觉双关",
        "desc": "一个图像同时是两样东西",
        "template": "An image that is simultaneously {subject_a} and {subject_b}, {relationship}, creative advertising poster",
    },
}

def build_prompt(technique: str, subject_a: str, subject_b: str, 
                 relationship: str) -> str:
    """从手法+关系描述生成完整prompt"""
    if technique not in TECHNIQUES:
        raise ValueError(f"未知手法: {technique}，可选: {list(TECHNIQUES.keys())}")
    
    tmpl = TECHNIQUES[technique]["template"]
    prompt = tmpl.format(subject_a=subject_a, subject_b=subject_b, relationship=relationship)
    
    return prompt

def generate_image(prompt: str, output_path: str, size: str = "1024x1536"):
    """调用生图API生成图片"""
    api_url = os.environ.get("IMAGE_API_URL", "")
    api_key = os.environ.get("IMAGE_API_KEY", "")
    model = os.environ.get("IMAGE_MODEL", "gpt-image-1")
    
    if not api_url or not api_key:
        print("错误：未配置生图API。请设置 IMAGE_API_URL 和 IMAGE_API_KEY 环境变量，或在 scripts/.env 中配置。")
        sys.exit(1)
    
    print(f"生成图片中...")
    print(f"Prompt: {prompt}")
    print(f"Model: {model}")
    print(f"Size: {size}")
    
    # OpenAI兼容格式
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    
    payload = {
        "model": model,
        "prompt": prompt,
        "n": 1,
        "size": size,
    }
    
    # 支持DALL-E 3格式和gpt-image-1格式
    if "gpt-image" in model:
        # gpt-image-1 用 images/generations 端点，返回base64
        endpoint = f"{api_url.rstrip('/')}/v1/images/generations"
        payload["response_format"] = "b64_json"
    else:
        endpoint = f"{api_url.rstrip('/')}/v1/images/generations"
    
    response = requests.post(endpoint, headers=headers, json=payload, timeout=120)
    
    if response.status_code != 200:
        print(f"API错误: {response.status_code} {response.text}")
        sys.exit(1)
    
    data = response.json()
    
    # 保存图片
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    
    if "data" in data and len(data["data"]) > 0:
        item = data["data"][0]
        if "b64_json" in item:
            img_data = base64.b64decode(item["b64_json"])
            output.write_bytes(img_data)
        elif "url" in item:
            img_response = requests.get(item["url"], timeout=60)
            output.write_bytes(img_response.content)
        else:
            print(f"未知响应格式: {item.keys()}")
            sys.exit(1)
    else:
        print(f"API返回异常: {json.dumps(data, ensure_ascii=False)}")
        sys.exit(1)
    
    print(f"图片已保存: {output}")

def main():
    load_env()
    
    parser = argparse.ArgumentParser(description="创意种子 → 海报图片")
    parser.add_argument("--seed", required=True, help="种子文案")
    parser.add_argument("--technique", required=True, 
                       choices=list(TECHNIQUES.keys()),
                       help="视觉化手法")
    parser.add_argument("--subject-a", required=True, 
                       help="主体A（通常是受众/人物）")
    parser.add_argument("--subject-b", required=True, 
                       help="主体B（通常是产品/隐喻物）")
    parser.add_argument("--relationship", required=True,
                       help="同构关系描述（英文）")
    parser.add_argument("--output", default="~/Desktop/poster.png",
                       help="输出路径")
    parser.add_argument("--size", default="1024x1536",
                       help="图片尺寸（默认1024x1536海报比例）")
    parser.add_argument("--dry-run", action="store_true",
                       help="只打印prompt不调用API")
    
    args = parser.parse_args()
    
    prompt = build_prompt(args.technique, args.subject_a, args.subject_b,
                         args.relationship)
    
    if args.dry_run:
        print(f"种子: {args.seed}")
        print(f"手法: {TECHNIQUES[args.technique]['name']}")
        print(f"Prompt: {prompt}")
        return
    
    output = os.path.expanduser(args.output)
    generate_image(prompt, output, args.size)

if __name__ == "__main__":
    main()
