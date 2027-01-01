import json

DRUGS = {
    "aspirin": {"price": 8.99, "effective_date": "2026-01-15"},
    "ibuprofen": {"price": 12.99, "effective_date": "2026-05-18"},
    "amoxicillin": {"price": 8.09, "effective_date": "2025-12-08"},
    "zofran": {"price": 13.86, "effective_date": "2026-03-19"}
}

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    drug_name = params.get("drug_name", "")
    drug_name = drug_name.strip().lower()

    if not drug_name:
        return {
            "statusCode": 400, 
            "body": json.dumps({"error": "No name was sent!"})
        }
    drug = DRUGS.get(drug_name)
    if drug is None:
        return {
            "statusCode": 404, 
            "body": json.dumps({"error": "Drug name not found!"})
        }
    price = drug["price"]
    effective_date = drug["effective_date"]

    return {
        "statusCode": 200, 
        "body": json.dumps({
            "drug_name": drug_name,
            "price": price,
            "source": "Sample data is Fake!",
            "effective_date": effective_date 
            })
    }
