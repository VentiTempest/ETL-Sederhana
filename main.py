from utils.extract import extract_data_from_page
from utils.transform import clean_and_transform_data
from utils.load import save_to_csv
def main():
    base_url = 'https://fashion-studio.dicoding.dev/'
    all_products = []
    print(f"mainpage: {base_url}")
    try:
        products = extract_data_from_page(base_url)
        all_products.extend(products)
    except Exception as error:
        print(f"failed: {error}")
    for page_number in range(2, 51):
        page_url = f"{base_url}page{page_number}"
        print(f"scrapes-{page_number}: {page_url}")
        try:
            products = extract_data_from_page(page_url)
            all_products.extend(products)
        except Exception as error:
            print(f"failed{page_number}: {error}")
    if not all_products:
        print("Tidak ada data produk yang berhasil diambil. Program dihentikan.")
        return
    cleaned_data = clean_and_transform_data(all_products)
    save_to_csv(cleaned_data)
    print("saved!")
if __name__ == "__main__":
    main()