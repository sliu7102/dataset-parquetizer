import os
from pathlib import Path
import pandas as pd
import numpy as np

def convert_dataset_to_parquet(
    input_root: str = "dataset",
    output_root: str = "dataset_parquet"
):
    input_root = Path(input_root)
    output_root = Path(output_root)

    for path in input_root.rglob("*"):
        if not path.is_file():
            continue

        if path.suffix.lower() not in [".txt", ".csv"]:
            continue

        rel_path = path.relative_to(input_root)
        out_dir = output_root / rel_path.parent
        out_dir.mkdir(parents=True, exist_ok=True)

        out_file = out_dir / (path.stem + ".parquet")

        if path.suffix.lower() == ".txt":
            sep = "\t"   # 你现在的 txt 是制表符分隔
        else:
            sep = ","    # csv 默认逗号

        print(f"Reading: {path}  ->  Writing: {out_file}")

        try:
            # 1️⃣ 先全部按字符串读入，避免混合类型
            df = pd.read_csv(
                path,
                sep=sep,
                header=None,
                dtype=str,       # 所有列先当 string
                engine="python", # 更稳一点
                on_bad_lines="skip"  # 如果有极脏行就跳过（pandas>=1.3）
            )

            # 2️⃣ 去掉首尾空白，然后尽量转成 float，出错的转为 NaN
            for col in df.columns:
                df[col] = pd.to_numeric(
                    df[col].str.strip(),  # 去掉空格和换行
                    errors="coerce"       # 不能转的变 NaN
                )

            # 3️⃣ 保存为 parquet
            df.to_parquet(out_file, index=False)

        except Exception as e:
            print(f"⚠️ Failed on {path}: {e}")




if __name__ == "__main__":
    # 根据需要修改这两个目录名
    convert_dataset_to_parquet("./demoDataset", "./demoDataset_parquet")



    data = pd.read_parquet("./demoDataset_parquet/class C/REC5041_ch1.parquet").values
    data = data[16:20]
    print(data)

