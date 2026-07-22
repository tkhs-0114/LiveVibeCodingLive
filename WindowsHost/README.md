# 配信元Windowsの設定
## OBS_Studioの設定
ファイル->設定から
- 配信タブ(配信用サーバーを指定する)
    - サービス:`カスタム`
    - サーバー:`rtmp://{STREAM_SERVER_IP}/live`
    - ストリームキー:`mystream`
- 出力タブ(WebRTCを使用するために)
    - 出力モード:詳細
    - エンコーダ設定
        - プロファイル:`baseline`
        - チューン:`zerolatency`

配信開始ボタンから配信を開始できる