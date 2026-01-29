from extractor import extract_text, extract_tables
import os

def main():
    pdf_path = input("📥 Enter PDF file path: ").strip()

    if not os.path.exists(pdf_path):
        print("❌ File not found!")
        print("Entered path:", pdf_path)
        return

    print("\n📄 Extracting text from PDF...")
    text = extract_text(pdf_path)

    if not text.strip():
        print("⚠ No text found in PDF (probably scanned PDF)")
    else:
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("✅ Text saved to output.txt")

    print("\n📊 Extracting tables from PDF...")
    tables = extract_tables(pdf_path)

    if not tables:
        print("⚠ No tables found in PDF")
    else:
        for i, table in enumerate(tables):
            file_name = f"table_{i+1}.csv"
            table.to_csv(file_name, index=False)
            print(f"✅ Table saved as {file_name}")

    print("\n🎉 Process Completed!")

if __name__ == "__main__":
    main()
 