def lambda_handler(event, context):
    disease = event.get("disease", "healthy")

    advisory_map = {
        "healthy": "No action needed",
        "leaf_spot": "Apply fungicide spray",
        "blight": "Use copper-based pesticide"
    }

    message = advisory_map.get(disease, "Consult expert")

    return {
        "crop_type": "tomato",
        "disease_id": disease,
        "advisory": {"message": message}
    }