#!/usr/bin/env python3
"""
午夜回响启动脚本
Midnight Echo Launch Script
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 12):
        print("❌ 错误: 需要Python 3.12或更高版本")
        print(f"当前版本: {sys.version}")
        sys.exit(1)
    print(f"✅ Python版本检查通过: {sys.version}")

def check_uv_installed():
    """检查uv是否安装"""
    try:
        subprocess.run(["uv", "--version"], check=True, capture_output=True)
        print("✅ uv包管理器已安装")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ 错误: 未找到uv包管理器")
        print("请先安装uv: pip install uv")
        return False

def setup_environment():
    """设置环境"""
    print("🔧 设置开发环境...")
    
    # 检查虚拟环境
    venv_path = ".venv"
    if not os.path.exists(venv_path):
        print("📦 创建虚拟环境...")
        subprocess.run(["uv", "venv"], check=True)
    
    # 安装依赖
    print("📥 安装依赖包...")
    if platform.system() == "Windows":
        activate_cmd = ".venv\\Scripts\\activate"
        subprocess.run(f"{activate_cmd} && uv pip install -e .", shell=True, check=True)
    else:
        activate_cmd = "source .venv/bin/activate"
        subprocess.run(f"{activate_cmd} && uv pip install -e .", shell=True, check=True)
    
    print("✅ 环境设置完成")

def launch_app():
    """启动应用"""
    print("🚀 启动午夜回响...")
    print("=" * 50)
    print("🌙 Midnight Echo - 情感树洞与疗愈路径生成器")
    print("📱 应用将在浏览器中打开: http://localhost:8501")
    print("⏹️  按 Ctrl+C 停止应用")
    print("=" * 50)
    
    try:
        if platform.system() == "Windows":
            subprocess.run(".venv\\Scripts\\activate && streamlit run app.py", shell=True)
        else:
            subprocess.run("source .venv/bin/activate && streamlit run app.py", shell=True)
    except KeyboardInterrupt:
        print("\n👋 午夜回响已停止运行")
        print("感谢使用，愿你内心平静 🌙")

def main():
    """主函数"""
    print("🌙 午夜回响 Midnight Echo")
    print("情感树洞与疗愈路径生成器")
    print("=" * 50)
    
    # 检查环境
    check_python_version()
    
    if not check_uv_installed():
        sys.exit(1)
    
    # 设置环境
    try:
        setup_environment()
    except subprocess.CalledProcessError as e:
        print(f"❌ 环境设置失败: {e}")
        sys.exit(1)
    
    # 启动应用
    launch_app()

if __name__ == "__main__":
    main()
