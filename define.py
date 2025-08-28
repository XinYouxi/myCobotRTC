# セッティングファイルのパス
import numpy as np
import pandas as pd

setting_file_path = "setting/setting.txt"

def read_setting(file_path):
    settings = {}
    # 設定ファイルを読み込んで、"="で分割して辞書に格納
    with open(file_path, 'r') as file:
        for line in file:
            if "=" in line:
                key, value = line.strip().split('=')
                settings[key.strip()] = value.strip()
    # 辞書をDataFrameに変換
    df = pd.DataFrame(list(settings.items()), columns=['Setting', 'Value'])

    # 罫線付きで表示
    print(tabulate(df, headers='keys', tablefmt='grid'))
    return settings