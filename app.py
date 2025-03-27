import streamlit as st
import os
import dotenv
import uuid
import datetime
import logging
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from azure.storage.blob import BlobServiceClient
from utils.logger import setup_logger
from services.extract_data import extract_data

# Setup Logging

# Load environment variables
dotenv.load_dotenv()
logger = setup_logger('app', 'app.log')
# Azure Storage Configuration
AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
AZURE_STORAGE_CONTAINER_NAME = os.getenv("AZURE_STORAGE_CONTAINER_NAME")

st.text(AZURE_STORAGE_CONNECTION_STRING)
st.text(AZURE_STORAGE_CONTAINER_NAME)

if not AZURE_STORAGE_CONNECTION_STRING or not AZURE_STORAGE_CONTAINER_NAME:
    st.error("Azure Storage Configuration is missing!")
else:
    # Initialize Blob Service Client
    blob_service_client = BlobServiceClient.from_connection_string(AZURE_STORAGE_CONNECTION_STRING)
    container_client = blob_service_client.get_container_client(AZURE_STORAGE_CONTAINER_NAME)

    # Function to upload file to Azure Blob Storage
    def upload_to_blob(file_obj, original_filename):
        try:
            unique_filename = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{original_filename}"
            blob_client = container_client.get_blob_client(unique_filename)
            logging.info(f"Uploading {unique_filename} to blob storage...")
            blob_client.upload_blob(file_obj, overwrite=True)
            logging.info(f"Successfully uploaded {unique_filename} to blob storage.")
            try:
                extraction_result = extract_data(unique_filename)

                if extraction_result.get("status") == "success":
                    logging.info(f"Extraction completed successfully. Extracted data stored in: {extraction_result.get('blob_name')}")
                else:
                    logging.error(f"Extraction failed for {unique_filename}. Reason: {extraction_result.get('message')}")

            except Exception as e:
                logging.exception(f"Unhandled error in blob trigger function for blob {myblob.name}: {str(e)}")
            return True, unique_filename, None
        except Exception as e:
            logging.error(f"Error uploading {unique_filename} to blob storage: {str(e)}")
            return False, None, str(e)

    # Streamlit App
    st.title("Upload and Process Loss Run Reports")

    uploaded_files = st.file_uploader("Upload PDFs", type=["pdf"], accept_multiple_files=True)

    if st.button("Upload & Process"):
        if uploaded_files:
            st.subheader("Upload Progress:")
            for uploaded_file in uploaded_files:
                with st.spinner(f"Uploading {uploaded_file.name}..."):
                    success, unique_filename, error = upload_to_blob(uploaded_file, uploaded_file.name)
                    if success:
                        st.success(f"Uploaded {uploaded_file.name} to Azure Blob Storage ✅")
                    else:
                        st.error(f"Failed to upload {uploaded_file.name}: {error}")

            st.info("Uploaded files will be automatically processed by the Azure Blob Trigger function.")

            st.subheader("Uploaded Files:")
            for uploaded_file in uploaded_files:
                st.write(f"- {uploaded_file.name}")
        else:
            st.warning("Please upload at least one PDF file.")
