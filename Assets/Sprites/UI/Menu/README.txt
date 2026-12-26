主選單與挑戰準備頁 UI（codeart2d 以程式繪製，未使用圖像模型）
1 art px = 4 screen px（1920x1080 參考解析度）。Sprite 2D/UI、Point、無壓縮、Full Rect，用原始尺寸（不切 9-slice）。
例外：select_frame.png 是 9-slice，border 四邊 40，Image Type = Sliced、關閉 Fill Center。

menu_btn_primary_*  504x124   menu_btn_wood_*  360x96   menu_option_*  416x120   stage_card_*  416x352
游標 cursor_spoon.png 的右緣壓在按鈕左緣內側 40px（MenuCursor offset = -40）。
重新產生：Documents/art/menu-ui/source/build_ui.py（游標：build_cursor_spoon.py，取自 spoon-fall 的小湯匙）
