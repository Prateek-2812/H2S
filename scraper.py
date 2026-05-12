import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def get_companies():
    all_links = []
    print("Step 1: Collecting company links from 5 pages...")
    
    for i in range(1, 6):
        url = "https://www.ambitionbox.com/list-of-companies?page=" + str(i)
        print("Fetching page " + str(i) + "...")
        
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        
        headings = soup.find_all("h2")
        for h in headings:
            name = h.get_text().strip()
            
            if "Popular" in name or "Companies in" in name or len(name) < 2:
                continue
            
            slug = name.lower()
            slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")
            
            link = "https://www.ambitionbox.com/overview/" + slug + "-overview"
            
            all_links.append({"name": name, "link": link})
        
        time.sleep(2)
        
    return all_links[:50]

def get_company_details(company_name, url):
    print("Getting details for: " + company_name)
    
    data = {
        "company_name": company_name,
        "company_profile_url": url,
        "overall_rating": "",
        "total_reviews": "",
        "industry": "",
        "company_description": "",
        "rating_job_security": "",
        "rating_work_life_balance": "",
        "rating_salary_benefits": "",
        "rating_promotions_appraisal": "",
        "rating_work_satisfaction": "",
        "rating_company_culture": "",
        "rating_skill_development": ""
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 404:
            new_name = company_name.lower().replace("&", "and").replace("'", "")
            new_slug = re.sub(r"[^a-z0-9]+", "-", new_name).strip("-")
            url = "https://www.ambitionbox.com/overview/" + new_slug + "-overview"
            response = requests.get(url, headers=headers, timeout=10)
            data["company_profile_url"] = url

        soup = BeautifulSoup(response.text, "html.parser")
        
        script_tag = soup.find("script", id="__NEXT_DATA__")
        if script_tag:
            json_data = json.loads(script_tag.string)
            page_props = json_data["props"]["pageProps"]
            
            header = page_props.get("companyHeaderData", {})
            data["overall_rating"] = header.get("rating", "")
            data["total_reviews"] = header.get("reviewsCount", "")
            
            info_tags = header.get("infoTags", [])
            industries = []
            for tag in info_tags:
                if not tag.get("type"):
                    industries.append(tag.get("name", ""))
            data["industry"] = ", ".join(industries[:3])
            
            meta = page_props.get("companyMetaInformation", {})
            desc = meta.get("description") or meta.get("shortBio") or ""
            desc = re.sub(r"<[^>]+>", "", desc).replace("&amp;", "&").replace("&nbsp;", " ").strip()
            data["company_description"] = desc
            
            agg = page_props.get("aggregatedRatingsData", {}).get("ratingDistribution", {}).get("data", {})
            ratings = agg.get("ratingsTwoDecimal", agg.get("ratings", {}))
            
            data["rating_job_security"] = ratings.get("jobSecurityRating", "")
            data["rating_work_life_balance"] = ratings.get("workLifeRating", "")
            data["rating_salary_benefits"] = ratings.get("compensationBenefitsRating", "")
            data["rating_promotions_appraisal"] = ratings.get("careerGrowthRating", "")
            data["rating_work_satisfaction"] = ratings.get("workSatisfactionRating", "")
            data["rating_company_culture"] = ratings.get("companyCultureRating", "")
            data["rating_skill_development"] = ratings.get("skillDevelopmentRating", "")

    except Exception as e:
        print("Error getting details: " + str(e))
        
    return data

def main():
    print("--- Starting Scraper ---")
    
    list_of_companies = get_companies()
    
    final_results = []
    
    for company in list_of_companies:
        details = get_company_details(company["name"], company["link"])
        final_results.append(details)
        time.sleep(1)
    
    print("--- Saving to CSV ---")
    
    columns = [
        "company_name", "company_profile_url", "overall_rating", "total_reviews",
        "industry", "company_description", "rating_job_security",
        "rating_work_life_balance", "rating_salary_benefits",
        "rating_promotions_appraisal", "rating_work_satisfaction",
        "rating_company_culture", "rating_skill_development"
    ]
    
    with open("ambitionbox_companies.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(final_results)
        
    print("Done! Scraped 50 companies.")

if __name__ == "__main__":
    main()
