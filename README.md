# LearnNLP_EnVi_Tech 🇻🇳🇬🇧

## 📚 Dự Án Học NLP: Vừa Lý Thuyết - Vừa Thực Hành

Đây là dự án nghiên cứu và thực hành NLP, được xây dựng dựa trên:
- **Sách giáo khoa**: "Speech and Language Processing" (3rd Ed) - Dan Jurafsky & James H. Martin
- **Dataset**: [EnVi-Tech-Reasoning-SFT](https://huggingface.co/datasets/kotorii1/EnVi-Tech-Reasoning-SFT) - 15,115 cặp câu En-Vi trong domain Tech & Reasoning

## 🗂️ Cấu Trúc Dự Án

```
LearnNLP_EnVi_Tech/
├── data/
│   ├── raw/                    # Dữ liệu gốc (15k samples)
│   └── processed/              # Dữ liệu sau xử lý
├── notebooks/                  # 📓 Nơi học + code chính
│   ├── 00_EDA_Dataset.ipynb    # Khám phá dữ liệu
│   ├── 01_Text_Processing.ipynb
│   ├── 02_Vector_Semantics.ipynb
│   ├── 03_Transformer_Architecture.ipynb
│   └── 04_Machine_Translation.ipynb
├── references/                 # PDF sách + tài liệu tham khảo
│   └── ed3book.pdf
├── src/                        # Code Python thuần
└── requirements.txt
```

## 🎯 Lộ Trình Học

| Notebook | Chương Sách | Nội Dung |
|----------|-------------|----------|
| `00_EDA` | - | Khám phá dataset: phân bố category, độ dài câu, từ vựng |
| `01_Text_Processing` | Ch.2 | Regex, Tokenization, Vietnamese word segmentation |
| `02_Vector_Semantics` | Ch.6 | Word2Vec, TF-IDF, Cosine similarity |
| `03_Transformer` | Ch.9-10 | Attention mechanism, Encoder-Decoder |
| `04_Translation` | Ch.13 | Fine-tune pre-trained model cho En→Vi |

## 🚀 Bắt Đầu

```bash
# 1. Cài đặt dependencies
pip install -r requirements.txt

# 2. Tải dataset (nếu chưa có)
python src/download_dataset.py

# 3. Mở VS Code và bắt đầu với notebook đầu tiên!
code .
```

## 📊 Dataset Info

- **Total samples**: 15,115 cặp câu
- **Categories**: 
  - `tech_*`: Hardware, CUDA, Coding, ML Ops
  - `logic_*`: Algorithm, Math, Reasoning
  - `social_*`: Slang, Idioms (cultural nuance)
- **Format**: `en` (English), `vi` (Vietnamese), `category`

## 📖 Tham Khảo

- [Speech and Language Processing (3rd Ed)](https://web.stanford.edu/~jurafsky/slp3/)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [underthesea - Vietnamese NLP Toolkit](https://github.com/undertheseanlp/underthesea)

---
*Made with ❤️ by Kotori - Focus on High-Performance AI Systems*
