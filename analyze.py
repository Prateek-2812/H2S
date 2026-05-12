import csv

def analyze_data():
    print("Reading CSV data...")
    
    try:
        with open("ambitionbox_companies.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)
            
        print("Total companies found: " + str(len(data)))
        
        all_ratings = []
        for row in data:
            if row["overall_rating"]:
                all_ratings.append(float(row["overall_rating"]))
        
        if all_ratings:
            avg = sum(all_ratings) / len(all_ratings)
            print("Average Rating of all companies: " + str(round(avg, 2)))
        
        print("\nTop 5 Companies by Rating:")
        
        sorted_data = sorted(data, key=lambda x: float(x["overall_rating"] or 0), reverse=True)
        
        for i in range(5):
            company = sorted_data[i]
            print(str(i+1) + ". " + company["company_name"] + " - Rating: " + company["overall_rating"])

    except Exception as e:
        print("Error reading file: " + str(e))

if __name__ == "__main__":
    analyze_data()
