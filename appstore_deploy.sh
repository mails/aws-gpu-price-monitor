#!/bin/bash
# App Store 自动部署脚本
# 功能：自动打包IPA、上传、创建App记录、提交审核

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 配置检查
CONFIG_FILE="$SCRIPT_DIR/.appstore_config"

echo_deploy() {
    echo -e "${GREEN}[部署]${NC} $1"
}

echo_warn() {
    echo -e "${YELLOW}[警告]${NC} $1"
}

echo_error() {
    echo -e "${RED}[错误]${NC} $1"
}

# 检查配置文件
check_config() {
    echo_deploy "检查App Store Connect配置..."

    if [ ! -f "$CONFIG_FILE" ]; then
        echo_error "配置文件不存在: $CONFIG_FILE"
        echo ""
        echo "请创建配置文件，参考: .appstore_config.example"
        echo ""
        echo "步骤："
        echo "1. 登录 App Store Connect (appstoreconnect.apple.com)"
        echo "2. 进入 Users and Access > Keys"
        echo "3. 创建新的 API Key，选择 'App Manager' 角色"
        echo "4. 下载私钥文件（.p8）"
        echo "5. 记录 Key ID 和 Issuer ID"
        echo "6. 填写 .appstore_config 文件"
        return 1
    fi

    source "$CONFIG_FILE"

    if [ -z "$KEY_ID" ] || [ -z "$ISSUER_ID" ] || [ -z "$PRIVATE_KEY_PATH" ]; then
        echo_error "配置文件不完整，请检查 KEY_ID, ISSUER_ID, PRIVATE_KEY_PATH"
        return 1
    fi

    if [ ! -f "$PRIVATE_KEY_PATH" ]; then
        echo_error "私钥文件不存在: $PRIVATE_KEY_PATH"
        return 1
    fi

    echo_deploy "配置检查通过"
    return 0
}

# 检查xcodebuild
check_xcodebuild() {
    if ! command -v xcodebuild &> /dev/null; then
        echo_error "xcodebuild 未安装"
        return 1
    fi

    if ! command -v python3 &> /dev/null; then
        echo_error "python3 未安装"
        return 1
    fi

    # 检查PyJWT（用于API认证）
    if ! python3 -c "import jwt" 2>/dev/null; then
        echo_warn "正在安装 PyJWT..."
        pip3 install pyjwt
    fi

    # 检查requests库
    if ! python3 -c "import requests" 2>/dev/null; then
        echo_warn "正在安装 requests..."
        pip3 install requests
    fi
}

# 从项目获取信息
get_project_info() {
    local project_dir="$1"

    # 如果是 .xcodeproj 文件，取其父目录
    if [[ "$project_dir" == *".xcodeproj" ]]; then
        project_dir=$(dirname "$project_dir")
    fi

    # 从app_design.json读取
    if [ -f "$SCRIPT_DIR/app_design.json" ]; then
        APP_NAME=$(python3 -c "import json; print(json.load(open('$SCRIPT_DIR/app_design.json'))['app_name'])")
        ORIGINAL_NAME=$(python3 -c "import json; print(json.load(open('$SCRIPT_DIR/app_design.json'))['original_name'])")
        BUNDLE_ID="com.autoapp.$(echo $APP_NAME | tr '[:upper:]' '[:lower:]')"
    else
        echo_error "app_design.json 不存在，请先运行 western_199_build.sh"
        return 1
    fi

    echo_deploy "项目信息:"
    echo "  App名称: $ORIGINAL_NAME"
    echo "  Bundle ID: $BUNDLE_ID"
    echo "  项目目录: $project_dir"
}

# 构建IPA
build_ipa() {
    local project_dir="$1"
    local scheme="$2"
    local output_dir="$SCRIPT_DIR/dist"

    echo_deploy "开始构建IPA..."

    mkdir -p "$output_dir"

    # 找到正确的 .xcodeproj 文件
    local xcodeproj_path=""
    if [ -d "$project_dir/$scheme.xcodeproj" ]; then
        xcodeproj_path="$project_dir/$scheme.xcodeproj"
    elif [ -d "$project_dir" ] && [[ "$project_dir" == *".xcodeproj" ]]; then
        xcodeproj_path="$project_dir"
        project_dir=$(dirname "$project_dir")
    else
        # 查找目录下的 .xcodeproj
        local found_proj=$(ls -d "$project_dir"/*.xcodeproj 2>/dev/null | head -1)
        if [ -n "$found_proj" ]; then
            xcodeproj_path="$found_proj"
        fi
    fi

    if [ -z "$xcodeproj_path" ] || [ ! -d "$xcodeproj_path" ]; then
        echo_error "找不到.xcodeproj文件在: $project_dir"
        return 1
    fi

    echo_deploy "使用项目文件: $xcodeproj_path"

    # 清理旧构建
    echo_deploy "清理旧构建..."
    xcodebuild clean \
        -project "$xcodeproj_path" \
        -scheme "$scheme" \
        -quiet 2>/dev/null || true

    # 构建Archive
    echo_deploy "构建Archive..."
    xcodebuild archive \
        -project "$xcodeproj_path" \
        -scheme "$scheme" \
        -configuration Release \
        -archivePath "$output_dir/$scheme.xcarchive" \
        -allowProvisioningUpdates \
        DEVELOPMENT_TEAM=K44N94HF12

    if [ $? -ne 0 ]; then
        echo_error "Archive构建失败"
        return 1
    fi

    echo_deploy "Archive构建成功"

    # 导出IPA
    echo_deploy "导出IPA..."

    # 创建导出选项plist
    cat > "$output_dir/ExportOptions.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>method</key>
    <string>app-store</string>
    <key>signingStyle</key>
    <string>automatic</string>
    <key>teamID</key>
    <string>K44N94HF12</string>
    <key>uploadBitcode</key>
    <true/>
    <key>uploadSymbols</key>
    <true/>
</dict>
</plist>
EOF

    xcodebuild -exportArchive \
        -archivePath "$output_dir/$scheme.xcarchive" \
        -exportOptionsPlist "$output_dir/ExportOptions.plist" \
        -exportPath "$output_dir" \
        -allowProvisioningUpdates

    if [ $? -ne 0 ]; then
        echo_error "IPA导出失败"
        return 1
    fi

    IPA_PATH="$output_dir/$scheme.ipa"

    if [ -f "$IPA_PATH" ]; then
        echo_deploy "✅ IPA构建成功: $IPA_PATH"
        echo "   文件大小: $(du -h "$IPA_PATH" | cut -f1)"
        return 0
    else
        echo_error "IPA文件未找到"
        return 1
    fi
}

# 上传到App Store Connect
upload_to_appstore() {
    local ipa_path="$1"
    local bundle_id="$2"

    echo_deploy "上传到App Store Connect..."

    # 检查Transporter
    if command -v transporter &> /dev/null; then
        echo_deploy "使用Transporter上传..."
        transporter upload "$ipa_path"

        if [ $? -eq 0 ]; then
            echo_deploy "✅ 上传成功"
            return 0
        else
            echo_error "Transporter上传失败"
            return 1
        fi
    else
        echo_warn "Transporter未安装，尝试使用 altool..."
        return 1
    fi
}

# 使用API创建App记录
create_app_record() {
    local bundle_id="$1"
    local app_name="$2"
    local version="$3"

    echo_deploy "创建App Store Connect记录..."

    python3 << PYEOF
import sys
sys.path.insert(0, '$SCRIPT_DIR/scripts')
from appstore_api import create_api_client

try:
    api = create_api_client('$CONFIG_FILE')

    # 创建App
    result = api.create_app(
        name='$app_name',
        bundle_id='$bundle_id',
        platform='IOS'
    )

    if result.get('data'):
        app = result['data']
        app_id = app['id']
        print(f"✅ App created with ID: {app_id}")

        # 创建版本
        version_result = api.create_app_store_version(
            app_id=app_id,
            version_string='$version'
        )

        if version_result.get('data'):
            version_id = version_result['data']['id']
            print(f"✅ Version $version created with ID: {version_id}")

            # 输出供后续使用
            with open('$SCRIPT_DIR/.last_app_info', 'w') as f:
                f.write(f"APP_ID={app_id}\n")
                f.write(f"VERSION_ID={version_id}\n")
                f.write(f"BUNDLE_ID={bundle_id}\n")

    else:
        print("❌ App creation failed")
        sys.exit(1)

except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
PYEOF

    return $?
}

# 主部署流程
deploy_to_appstore() {
    local project_dir="$1"

    echo ""
    echo "============================================================"
    echo "🚀 App Store 自动部署"
    echo "============================================================"
    echo ""

    # 检查配置
    check_config || return 1
    check_xcodebuild

    # 获取项目信息
    get_project_info "$project_dir" || return 1

    local scheme="$APP_NAME"
    local version="1.0.0"

    echo ""

    # 构建IPA
    echo ""
    echo_deploy "步骤1/4: 构建IPA"
    echo "------------------------------------------------------------"
    build_ipa "$project_dir" "$scheme" || {
        echo_error "构建失败"
        return 1
    }

    # 创建App Store记录
    echo ""
    echo_deploy "步骤2/4: 创建App Store Connect记录"
    echo "------------------------------------------------------------"
    create_app_record "$BUNDLE_ID" "$ORIGINAL_NAME" "$version" || {
        echo_error "创建App记录失败"
        return 1
    }

    # 上传IPA
    echo ""
    echo_deploy "步骤3/4: 上传IPA到App Store"
    echo "------------------------------------------------------------"
    upload_to_appstore "$IPA_PATH" "$BUNDLE_ID" || {
        echo_warn "上传可能需要手动完成"
        echo "请使用Transporter上传: transporter upload $IPA_PATH"
    }

    # 提交审核
    echo ""
    echo_deploy "步骤4/4: 提交审核"
    echo "------------------------------------------------------------"
    echo_warn "请在App Store Connect中完成以下步骤:"
    echo "1. 上传构建版本"
    echo "2. 填写App信息（截图、描述、关键词等）"
    echo "3. 提交审核"
    echo ""
    echo "访问: https://appstoreconnect.apple.com"

    echo ""
    echo "============================================================"
    echo "✅ 部署流程完成!"
    echo "============================================================"
    echo ""
    echo "📋 后续步骤:"
    echo "1. 打开Xcode -> Window -> Orgnizer"
    echo "2. 验证构建版本已上传"
    echo "3. 登录 App Store Connect 填写完整App信息"
    echo "4. 提交审核"
    echo ""
}

# 仅打包
build_only() {
    local project_dir="$1"

    echo ""
    echo "============================================================"
    echo "🔨 仅构建IPA"
    echo "============================================================"
    echo ""

    check_xcodebuild

    # 处理路径修正 - 如果project_dir应该是项目根目录，不是.xcodeproj
    if [[ "$project_dir" == *".xcodeproj" ]]; then
        project_dir=$(dirname "$project_dir")
    fi

    get_project_info "$project_dir" || return 1

    local scheme="$APP_NAME"

    echo ""
    build_ipa "$project_dir" "$scheme" || return 1

    echo ""
    echo "============================================================"
    echo "✅ 构建完成!"
    echo "============================================================"
    echo ""
    echo "IPA位置: $IPA_PATH"
    echo ""
    echo "下一步:"
    echo "1. 使用Transporter上传: transporter upload $IPA_PATH"
    echo "2. 或运行 ./appstore_deploy.sh deploy 进行完整部署"
}

# 显示帮助
show_help() {
    echo "App Store 自动部署工具"
    echo ""
    echo "用法: $0 [命令] [项目目录]"
    echo ""
    echo "命令:"
    echo "  build     仅构建IPA"
    echo "  deploy   构建并准备部署"
    echo "  upload    上传已有IPA"
    echo "  help     显示帮助"
    echo ""
    echo "示例:"
    echo "  $0 build                      # 构建最新生成的项目"
    echo "  $0 build build/VoiceMorph1234  # 构建指定项目"
    echo "  $0 deploy                     # 完整部署流程"
    echo ""
}

# 主入口
main() {
    local command="${1:-help}"
    local project_dir="${2:-$SCRIPT_DIR/build}"

    # 查找最新的构建项目
    if [ -d "$project_dir" ]; then
        # 获取最新的项目目录
        local latest_dir=$(ls -td "$project_dir"/*/ 2>/dev/null | head -1)
        if [ -n "$latest_dir" ]; then
            project_dir="$latest_dir"
        fi
    fi

    # 移除末尾斜杠
    project_dir="${project_dir%/}"

    case "$command" in
        build)
            build_only "$project_dir"
            ;;
        deploy)
            deploy_to_appstore "$project_dir"
            ;;
        upload)
            echo_warn "上传功能需要Transporter工具"
            echo "请先安装: brew install transporter"
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            echo_error "未知命令: $command"
            show_help
            return 1
            ;;
    esac
}

# 如果直接运行此脚本
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    main "$@"
fi
