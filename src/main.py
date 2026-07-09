from utils import clean_text

def main():
    raw_condition = "Lung Cancer"
    cleaned_condition = clean_text(raw_condition)
    
    print(f"Raw condition: {raw_condition}")
    print(f"Cleaned condition: {cleaned_condition}")
    
if __name__ == "__main__":
    main()