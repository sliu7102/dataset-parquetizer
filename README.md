# dataset-parquetizer
A lightweight and high-performance tool for converting large **TXT/CSV datasets** into Parquet format. Preserves directory structure, reduces file size, and accelerates data loading for analytics and ML workflows.

# 🚀 Overview

Working with large datasets stored as .txt or .csv files is common in data engineering, scientific research, and machine learning.
However, plain text files come with several limitations:

- **Large storage footprint**
- **Slow read performance**
- **No compression or data typing**
- **Inconsistent formatting across files**

To address these issues, this tool provides an automated pipeline for:

- Recursively scanning a dataset directory
- Loading all `.txt` and `.csv` files (without headers)
- Converting them into optimized `.parquet` files
- Re-creating the same folder structure under a new dataset_parquet root
- Ensuring clean numeric data conversion for robust downstream use

This project aims to provide a **simple, reproducible, and scalable** solution for anyone working with large raw text datasets.

# ✨ Features

- **🔍 Recursive directory search**

    Automatically detects all TXT and CSV files inside nested folders.

- **🔄 Preserves folder structure**
    
    The output dataset_parquet/ mirrors the original dataset layout.

- **⚡ Fast and optimized Parquet output**

    Uses pyarrow for high-performance serialization.

- **🧹 Automatic numeric parsing**

    Converts scientific notation and tab-separated values into clean float columns.

- **🛡️ Robust to messy data**
    
    Invalid values are coerced to NaN instead of throwing exceptions.

- **📦 Massive size reduction**

    Parquet reduces storage requirements by up to 80–95% for TXT/CSV data.


# 📁 Directory Structure Example

```md
dataset/
 ├── classA/
 │    ├── REC3642_ch1.txt
 │    ├── REC3642_ch2.txt
 │    └── sample.csv
 └── classB/
      ├── exp01.txt
      └── exp02.csv

```

After conversion:


```md
dataset_parquet/
 ├── classA/
 │    ├── REC3642_ch1.parquet
 │    ├── REC3642_ch2.parquet
 │    └── sample.parquet
 └── classB/
      ├── exp01.parquet
      └── exp02.parquet


```


# 🛠 Installation

Install required libraries:

pip install pandas pyarrow



# 🤝 Contributing

Contributions are welcome!

Feel free to open issues or submit pull requests for:

- Performance improvements
- Additional file format support
- Parallel processing
- Enhanced data cleaning options

# 📄 License

MIT License — free for personal and commercial use.

# ❤️ Acknowledgments

This project was built to help researchers, engineers, and analysts work more efficiently with large-scale raw datasets. If it saves you hours of manual work — mission accomplished.