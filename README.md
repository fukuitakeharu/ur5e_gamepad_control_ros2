# UR5e Gamepad Control for ROS2

Universal Robots UR5eをLogitech F310ゲームパッドで操作するシステム

![ROS2](https://img.shields.io/badge/ROS2-Jazzy-blue)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-orange)
![Python](https://img.shields.io/badge/Python-3.12-green)

## 🎯 特徴

- ✅ ゲームパッドでUR5eの全6軸を直感的に操作
- ✅ Rボタンでモード切り替え（Joint1-4 ↔ Joint5-6）
- ✅ ちらつきゼロの安定動作
- ✅ 1コマンドで起動
- ✅ シミュレーションから実機へ簡単移行

## 🚀 クイックスタート
```bash
# 1. このリポジトリをクローン
git clone https://github.com/YOUR_USERNAME/ur5e_gamepad_control_ros2.git
cd ur5e_gamepad_control_ros2

# 2. ファイルをホームディレクトリにコピー
cp start_ur5e_gamepad.sh ~/
cp ur5e_joy_control.py ~/
chmod +x ~/start_ur5e_gamepad.sh
chmod +x ~/ur5e_joy_control.py

# 3. 起動
~/start_ur5e_gamepad.sh
```

## 📋 必要なもの

- Ubuntu 24.04
- ROS2 Jazzy
- Logitech Gamepad F310
```bash
# URパッケージのインストール
sudo apt install -y ros-jazzy-ur ros-jazzy-ur-description
```

## 🎮 操作方法

### Rボタン: モード切り替え

**MODE 0: Joint 1-4**
- 左スティック: Joint 1 & 2
- 右スティック: Joint 3 & 4

**MODE 1: Joint 5-6**
- 左スティック↑↓: Joint 5
- 右スティック←→: Joint 6

詳細は [セットアップガイド](ur5e_setup_guide.md) を参照

## 📚 ドキュメント

- [セットアップガイド](ur5e_setup_guide.md) - 詳細な構築手順
- [クイックリファレンス](ur5e_quick_reference.md) - よく使うコマンド集

## 🏗️ ファイル構成
```
ur5e_gamepad_control_ros2/
├── README.md                    # このファイル
├── start_ur5e_gamepad.sh        # 起動スクリプト
├── ur5e_joy_control.py          # ゲームパッドコントローラー
├── ur5e_setup_guide.md          # 詳細ガイド
└── ur5e_quick_reference.md      # クイックリファレンス
```

## 🔧 トラブルシューティング

ロボットが動かない場合:
```bash
# パブリッシャー数を確認（1であること）
ros2 topic info /joint_states

# クリーンアップして再起動
pkill -9 -f "ros2|rviz2|joy|python3"
ros2 daemon stop
ros2 daemon start
~/start_ur5e_gamepad.sh
```

## 🔌 実機接続

シミュレーションで動作確認後、実機に接続できます。

詳細は [セットアップガイド](ur5e_setup_guide.md#実機接続の準備) を参照

## 📝 ライセンス

Apache License 2.0

## 👤 作成者

fukui

## 🙏 謝辞

TM5-900での経験を活かし、安定動作するシステムを実現しました。

---

**Publisher count: 1を死守する** - これが成功の鍵です 🔑
