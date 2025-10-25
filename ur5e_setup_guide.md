# UR5e ゲームパッド操作 セットアップガイド

## 📋 システム構成
- OS: Ubuntu 24.04
- ROS: ROS2 Jazzy
- Python: 3.12
- ゲームパッド: Logitech Gamepad F310
- ロボット: Universal Robots UR5e

## ⚠️ 重要な注意事項
- **launchファイルの罠**: `view_ur.launch.py`は`joint_state_publisher`を起動するため、必ず停止が必要
- **パブリッシャー数の確認**: `ros2 topic info /joint_states`で`Publisher count: 1`を確認すること
- **クリーンな起動**: 必ず既存プロセスをクリーンアップしてから起動

---

## 🚀 クイックスタート

### 前提条件
- ROS2 Jazzyがインストール済み
- URパッケージがaptでインストール済み
```bash
