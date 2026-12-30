# drug-price-lookup

A small Python function on AWS Lambda. You give it a drug name and it gives back the price and the date that price took effect. I built it to start learning AWS.

**The prices are fake sample data. Do not use them for anything real.**

## Example

Request:

```json
{"queryStringParameters": {"drug_name": "aspirin"}}
```

Response:

```json
{
  "statusCode": 200,
  "body": "{\"drug_name\": \"aspirin\", \"price\": 8.99, \"source\": \"Sample data is Fake!\", \"effective_date\": \"2026-01-15\"}"
}
```

| Input | Status |
|---|---|
| A drug in the list (`aspirin`, `ibuprofen`) | 200 |
| A drug that is not in the list | 404 |
| No drug name | 400 |

Capital letters and extra spaces in the name are ignored.

## Run the tests

```bash
pip install pytest
pytest
```

## Where it is now

The function is deployed on Lambda and I have tested it in the AWS console. It does not have a web address yet. Next I want to add API Gateway, and later move the prices into a database.