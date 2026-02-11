import csv
import json
import sys

def clean_csv(input_file, output_file):
    """
    Flatten nested CSV structure - each contact becomes its own row.
    """
    cleaned_rows = []
    
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            company_name = row['company_name']
            company_name_citation = row['company_name_citation']
            sector = row['sector']
            sector_citation = row['sector_citation']
            
            # Parse the JSON contacts array
            try:
                contacts = json.loads(row['contacts'])
                
                # Create a row for each contact
                for contact in contacts:
                    cleaned_row = {
                        'company_name': company_name,
                        'company_name_citation': company_name_citation,
                        'sector': sector,
                        'sector_citation': sector_citation,
                        'contact_name': contact.get('name', ''),
                        'contact_name_citation': contact.get('name_citation', ''),
                        'job_title': contact.get('job_title', ''),
                        'job_title_citation': contact.get('job_title_citation', ''),
                        'linkedin_url': contact.get('linkedin_url', ''),
                        'linkedin_url_citation': contact.get('linkedin_url_citation', ''),
                        'office_phone': contact.get('office_phone', ''),
                        'office_phone_citation': contact.get('office_phone_citation', ''),
                        'email': contact.get('email', ''),
                        'email_citation': contact.get('email_citation', '')
                    }
                    cleaned_rows.append(cleaned_row)
                    
            except json.JSONDecodeError as e:
                print(f"Error parsing contacts for {company_name}: {e}")
                continue
    
    # Write to new CSV
    if cleaned_rows:
        fieldnames = [
            'company_name', 'company_name_citation', 'sector', 'sector_citation',
            'contact_name', 'contact_name_citation', 'job_title', 'job_title_citation',
            'linkedin_url', 'linkedin_url_citation', 'office_phone', 'office_phone_citation',
            'email', 'email_citation'
        ]
        
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(cleaned_rows)
        
        print(f"✅ Successfully cleaned! Created {len(cleaned_rows)} rows from nested data.")
        print(f"📁 Output: {output_file}")
    else:
        print("❌ No data to write.")

if __name__ == "__main__":
    input_file = "extract-data-2026-01-19.csv"
    output_file = "contacts_clean.csv"
    
    clean_csv(input_file, output_file)
