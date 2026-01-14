"""
Download EnVi-Tech-Reasoning-SFT dataset from Hugging Face
and save to data/raw directory
"""
from datasets import load_dataset
import pandas as pd
import os

def download_and_save():
    """Download dataset from HuggingFace and save as CSV/JSON"""
    print("📥 Đang tải dataset từ Hugging Face...")
    
    # Load dataset
    dataset = load_dataset("kotorii1/EnVi-Tech-Reasoning-SFT")
    
    # Convert to DataFrame
    df = dataset["train"].to_pandas()
    
    print(f"✅ Đã tải xong: {len(df)} samples")
    print(f"📊 Columns: {list(df.columns)}")
    
    # Create output directory
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "raw")
    os.makedirs(output_dir, exist_ok=True)
    
    # Save as CSV
    csv_path = os.path.join(output_dir, "envi_tech_reasoning.csv")
    df.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"💾 Saved CSV: {csv_path}")
    
    # Save as JSON
    json_path = os.path.join(output_dir, "envi_tech_reasoning.json")
    df.to_json(json_path, orient="records", force_ascii=False, indent=2)
    print(f"💾 Saved JSON: {json_path}")
    
    # Print sample
    print("\n📋 Sample data:")
    print(df.head(3).to_string())
    
    return df

if __name__ == "__main__":
    download_and_save()
