import azure.functions as func
import logging
from services.extract_data import extract_data
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
app = func.FunctionApp()

@app.blob_trigger(arg_name="myblob", path="lossrundashboard/{name}",
                               connection="lossrundashboard_STORAGE") 
def blob_trigger(myblob: func.InputStream):
    try:
        logging.info(f"Python blob trigger function processed blob"
                f"Name: {myblob.name}"
                f"Blob Size: {myblob.length} bytes")
        logging.info(f"Python blob trigger function processed blob"
                f"Name: {myblob.name}"
                f"Blob Size: {myblob.length} bytes")
        blob_name = myblob.name  # e.g., "loss-run-pdf-container/Chubb_Federal.pdf"
        container_name = "lossrundashboard"

        # Clean up blob name by removing the container name prefix
        prefix = f"{container_name}/"
        if blob_name.startswith(prefix):
            blob_name = blob_name[len(prefix):]  # e.g., "Chubb_Federal.pdf"

        logging.info(f"Starting PDF data extraction for: {blob_name}")

        # Call the extraction function
        extraction_result = extract_data(blob_name)

        if extraction_result.get("status") == "success":
            logging.info(f"Extraction completed successfully. Extracted data stored in: {extraction_result.get('blob_name')}")
        else:
            logging.error(f"Extraction failed for {blob_name}. Reason: {extraction_result.get('message')}")

    except Exception as e:
        logging.exception(f"Unhandled error in blob trigger function for blob {myblob.name}: {str(e)}")



@app.blob_trigger(arg_name="myblob", path="lossrundashboard/{name}",
                               connection="lossrunextraction_STORAGE") 
def BlobTrigger(myblob: func.InputStream):
    logging.info(f"Python blob trigger function processed blob"
                f"Name: {myblob.name}"
                f"Blob Size: {myblob.length} bytes")
