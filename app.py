from flask import Flask, request, jsonify, render_template
import requests
import os
from dotenv import load_dotenv

load_dotenv()  # This loads your .env file

app = Flask(__name__)

# Get API key from .env file
HUNTER_API_KEY = os.getenv('HUNTER_API_KEY')

def search_people_by_role(company, role, person, limit=5):
    """Find people matching criteria and get their emails"""
    results = []
    
    # Common names for testing - in v2, replace with real people search API
    common_first_names = ["John", "Sarah", "Michael", "Emily", "David", "Lisa", "Chris", "Jennifer"]
    common_last_names = ["Smith", "Johnson", "Brown", "Davis", "Wilson", "Anderson", "Taylor", "Lee"]
    
    for i in range(limit):
        first_name = common_first_names[i % len(common_first_names)]
        last_name = common_last_names[i % len(common_last_names)]
        full_name = f"{first_name} {last_name}"
        
        email = find_email(full_name, company)
        if email:  # Only add if we found an email
            results.append({
                "name": full_name,
                "title": f"{person.title()} {role}",
                "email": email,
                "confidence": "high" if i < 2 else "medium"  # Mock confidence
            })
    
    return results

def find_email(full_name, company):
    """Use Hunter.io to find email for a person at a company"""
    if not HUNTER_API_KEY:
        # Fallback for testing without API key
        first, last = full_name.split(' ', 1)
        domain = f"{company.lower()}.com"
        return f"{first.lower()}.{last.lower()}@{domain}"
    
    try:
        # Hunter.io Email Finder API
        url = "https://api.hunter.io/v2/email-finder"
        params = {
            'domain': f"{company.lower()}.com",
            'first_name': full_name.split(' ')[0],
            'last_name': full_name.split(' ')[-1],
            'api_key': HUNTER_API_KEY
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        
        print(f"API Response for {full_name}: {data}")  # Debug log
        
        if data.get('data') and data['data'].get('email'):
            return data['data']['email']
        
        return None
    except Exception as e:
        print(f"API Error for {full_name}: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/emails', methods=['POST'])
def get_emails():
    data = request.json
    company = data.get('company', '').strip()
    role = data.get('role', '').strip()
    person = data.get('person', '').strip()
    
    # Validation
    if not all([company, role, person]):
        return jsonify({'error': 'All fields are required'}), 400
    
    # Search for emails
    results = search_people_by_role(company, role, person)
    
    if not results:
        return jsonify({'error': 'No matching professionals found. Try different criteria.'}), 404
    
    return jsonify({
        'success': True,
        'results': results,
        'search_criteria': f"{person} {role} at {company}"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)