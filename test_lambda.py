from lambda_function import lambda_handler
import json

def test_missing_name():
    result = lambda_handler({}, None)
    assert result["statusCode"] == 400

def test_known_drug():
    result_1 = lambda_handler({"queryStringParameters": {"drug_name": "aspirin"}}, None)
    assert result_1["statusCode"] == 200
    body_1 = json.loads(result_1["body"])
    assert body_1["price"] == 8.99
    
    result_2 = lambda_handler({"queryStringParameters": {"drug_name": "ibuprofen"}}, None)
    assert result_2["statusCode"] == 200
    body_2 = json.loads(result_2["body"])
    assert body_2["price"] == 12.99

def test_unknown_drug():
    result = lambda_handler({"queryStringParameters": {"drug_name": "tylenol"}}, None)
    assert result["statusCode"] == 404