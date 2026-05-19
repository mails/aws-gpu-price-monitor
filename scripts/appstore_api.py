#!/usr/bin/env python3
"""
App Store Connect API 封装模块
用于自动创建App、上传IPA、提交审核
参考: https://developer.apple.com/documentation/appstoreconnectapi
"""
import os
import json
import time
import requests
from datetime import datetime
from pathlib import Path


class AppStoreConnectAPI:
    """App Store Connect API 封装类"""

    BASE_URL = "https://api.appstoreconnect.apple.com/v1"

    def __init__(self, key_id: str, issuer_id: str, private_key_path: str):
        """
        初始化API客户端

        Args:
            key_id: API Key ID（在App Store Connect创建）
            issuer_id: Issuer ID（类似 7e9df34c-0c3a-...）
            private_key_path: 私钥文件路径（.p8文件）
        """
        self.key_id = key_id
        self.issuer_id = issuer_id
        self.private_key_path = private_key_path
        self.token = self._generate_token()

    def _generate_token(self) -> str:
        """生成JWT Token用于API认证"""
        import jwt

        with open(self.private_key_path, 'r') as f:
            private_key = f.read()

        now = datetime.utcnow()
        payload = {
            "iss": self.issuer_id,
            "exp": int(time.time()) + 3600,  # 1小时后过期
            "aud": "appstoreconnect-v1"
        }
        headers = {
            "kid": self.key_id,
            "alg": "ES256",
            "typ": "JWT"
        }

        token = jwt.encode(payload, private_key, algorithm="ES256", headers=headers)
        return token

    def _headers(self) -> dict:
        """生成请求头"""
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    def _request(self, method: str, endpoint: str, data: dict = None) -> dict:
        """发送API请求"""
        url = f"{self.BASE_URL}{endpoint}"
        response = requests.request(
            method=method,
            url=url,
            headers=self._headers(),
            json=data
        )

        if response.status_code not in [200, 201, 204]:
            print(f"❌ API请求失败: {response.status_code}")
            print(f"   响应: {response.text}")
            response.raise_for_status()

        return response.json() if response.text else {}

    # ========== App 管理 ==========

    def list_apps(self, bundle_id: str = None) -> list:
        """列出所有App或根据bundleId筛选"""
        if bundle_id:
            return self._request("GET", f"/apps?filter[bundleId]={bundle_id}")
        return self._request("GET", "/apps")

    def get_app(self, app_id: str) -> dict:
        """获取指定App详情"""
        return self._request("GET", f"/apps/{app_id}")

    def create_app(
        self,
        name: str,
        bundle_id: str,
        platform: str = "IOS",
        primary_locale: str = "zh-Hans",
        sku: str = None
    ) -> dict:
        """
        在App Store Connect创建新App

        Args:
            name: App名称
            bundle_id: Bundle Identifier
            platform: 平台 (IOS, MAC, TVOS)
            primary_locale: 主要语言
            sku: SKU编号

        Returns:
            创建的App信息，包含id
        """
        # 检查是否已存在
        existing = self.list_apps(bundle_id)
        if existing.get("data") and len(existing["data"]) > 0:
            print(f"⚠️ App with bundleId {bundle_id} already exists")
            return existing["data"][0]

        data = {
            "data": {
                "type": "apps",
                "attributes": {
                    "name": name,
                    "bundleId": bundle_id,
                    "primaryLocale": primary_locale,
                    "sku": sku or bundle_id,
                    "platform": platform
                }
            }
        }

        result = self._request("POST", "/apps", data)
        print(f"✅ App created: {name} ({bundle_id})")
        return result

    # ========== App Store 版本管理 ==========

    def get_app_store_versions(self, app_id: str) -> list:
        """获取App的App Store版本列表"""
        result = self._request("GET", f"/apps/{app_id}/appStoreVersions")
        return result.get("data", [])

    def create_app_store_version(
        self,
        app_id: str,
        version_string: str,
        platform: str = "IOS"
    ) -> dict:
        """
        创建App Store版本

        Args:
            app_id: App ID
            version_string: 版本号 (如 "1.0.0")
            platform: 平台

        Returns:
            创建的版本信息
        """
        data = {
            "data": {
                "type": "appStoreVersions",
                "attributes": {
                    "versionString": version_string,
                    "platform": platform,
                    "releaseType": "AFTER_APPROVAL"  # 审核通过后自动发布
                },
                "relationships": {
                    "app": {
                        "data": {
                            "id": app_id,
                            "type": "apps"
                        }
                    }
                }
            }
        }

        result = self._request("POST", "/appStoreVersions", data)
        return result

    # ========== 审核信息管理 ==========

    def update_app_store_version_details(
        self,
        version_id: str,
        description: str,
        keywords: str = "",
        marketing_url: str = "",
        support_url: str = "",
        whats_new: str = ""
    ) -> dict:
        """
        更新App Store版本详情

        Args:
            version_id: App Store Version ID
            description: App描述
            keywords: 关键词（逗号分隔）
            marketing_url: 营销URL
            support_url: 支持URL
            whats_new: 本次更新内容
        """
        data = {
            "data": {
                "type": "appStoreVersionDetails",
                "id": version_id,
                "attributes": {
                    "locale": "zh-Hans",
                    "name": None,
                    "subtitle": None,
                    "privacyPolicyUrl": None,
                    "privacyPolicyText": None,
                    "availableDate": None,
                    "releaseNotes": whats_new,
                    "supportUrl": support_url,
                    "marketingUrl": marketing_url,
                    "promotionalText": None,
                    "description": description,
                    "keywords": keywords
                }
            }
        }

        return self._request("PATCH", f"/appStoreVersionDetails/{version_id}", data)

    # ========== 构建版本管理 ==========

    def list_builds(self, app_id: str) -> list:
        """列出App的所有构建版本"""
        result = self._request("GET", f"/apps/{app_id}/builds")
        return result.get("data", [])

    def get_latest_build(self, app_id: str) -> dict:
        """获取最新构建版本"""
        builds = self.list_builds(app_id)
        if builds:
            return builds[0]  # 按时间排序，最新的在前面
        return None

    # ========== App Store 版本提交 ==========

    def create_app_store_version_submission(
        self,
        app_store_version_id: str,
        build_id: str
    ) -> dict:
        """
        创建版本提交（提交审核）

        Args:
            app_store_version_id: App Store Version ID
            build_id: Build ID

        Returns:
            提交结果
        """
        data = {
            "data": {
                "type": "appStoreVersionSubmissions",
                "relationships": {
                    "appStoreVersion": {
                        "data": {
                            "id": app_store_version_id,
                            "type": "appStoreVersions"
                        }
                    },
                    "build": {
                        "data": {
                            "id": build_id,
                            "type": "builds"
                        }
                    }
                }
            }
        }

        result = self._request("POST", "/appStoreVersionSubmissions", data)
        print(f"✅ App submitted for review")
        return result

    # ========== 上传IPA ==========

    def get_upload_operations(self, app_id: str) -> dict:
        """
        获取上传所需的URL和参数

        Args:
            app_id: App ID

        Returns:
            上传信息，包含URL、asset-token等
        """
        data = {
            "data": {
                "type": "appUploadOperations",
                "attributes": {
                    "asset": {
                        "fileSize": 0,  # 会在后续更新
                        "fileName": "app.ipa",
                        "contentType": "application/octet-stream"
                    }
                },
                "relationships": {
                    "app": {
                        "data": {
                            "id": app_id,
                            "type": "apps"
                        }
                    }
                }
            }
        }

        return self._request("POST", "/appUploadOperations", data)


def load_config(config_path: str = ".appstore_config") -> dict:
    """从配置文件加载API凭证"""
    config_file = Path(config_path)

    if not config_file.exists():
        raise FileNotFoundError(
            f"配置文件不存在: {config_path}\n"
            f"请复制 .appstore_config.example 并填写你的API凭证"
        )

    config = {}
    with open(config_file, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    config[key.strip()] = value.strip()

    return config


def create_api_client(config_path: str = ".appstore_config") -> AppStoreConnectAPI:
    """根据配置创建API客户端"""
    config = load_config(config_path)

    return AppStoreConnectAPI(
        key_id=config.get('KEY_ID'),
        issuer_id=config.get('ISSUER_ID'),
        private_key_path=config.get('PRIVATE_KEY_PATH')
    )


# ========== CLI 工具 ==========

def main():
    """命令行工具入口"""
    import argparse

    parser = argparse.ArgumentParser(description="App Store Connect API 工具")
    parser.add_argument("action", choices=["list", "create", "status"],
                        help="操作类型")
    parser.add_argument("--bundle-id", help="Bundle Identifier")
    parser.add_argument("--name", help="App名称")
    parser.add_argument("--config", default=".appstore_config", help="配置文件路径")

    args = parser.parse_args()

    try:
        api = create_api_client(args.config)

        if args.action == "list":
            apps = api.list_apps(args.bundle_id)
            print(json.dumps(apps, indent=2, ensure_ascii=False))

        elif args.action == "create":
            if not args.name or not args.bundle_id:
                print("❌ 需要提供 --name 和 --bundle-id")
                return 1

            result = api.create_app(args.name, args.bundle_id)
            print(json.dumps(result, indent=2, ensure_ascii=False))

        elif args.action == "status":
            if not args.bundle_id:
                print("❌ 需要提供 --bundle-id")
                return 1

            apps = api.list_apps(args.bundle_id)
            if apps.get("data"):
                app = apps["data"][0]
                app_id = app["id"]
                versions = api.get_app_store_versions(app_id)
                print(f"App: {app['attributes']['name']}")
                print(f"Bundle ID: {app['attributes']['bundleId']}")
                print(f"App ID: {app_id}")
                if versions:
                    latest = versions[0]
                    print(f"Latest Version: {latest['attributes']['versionString']}")
                    print(f"Status: {latest['attributes']['appStoreState']}")

    except Exception as e:
        print(f"❌ 错误: {e}")
        return 1

    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
