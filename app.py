import streamlit as st
import os
import datetime
from azure.storage.blob import BlobServiceClient

# -------------------------------
# Streamlit Page Setup
# -------------------------------
st.set_page_config(
    page_title="Loss Run Report Uploader",
    page_icon="📄",
    layout="wide"
)

# -------------------------------
# Azure Config
# -------------------------------
AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
AZURE_STORAGE_CONTAINER_NAME = os.getenv("AZURE_STORAGE_CONTAINER_NAME")

# -------------------------------
# Session State Initialization
# -------------------------------
if "uploaded_files_info" not in st.session_state:
    st.session_state.uploaded_files_info = []

# -------------------------------
# Azure Blob Client Setup
# -------------------------------
if not AZURE_STORAGE_CONNECTION_STRING or not AZURE_STORAGE_CONTAINER_NAME:
    st.error("❌ Azure Storage configuration is missing.")
    st.stop()

try:
    blob_service_client = BlobServiceClient.from_connection_string(AZURE_STORAGE_CONNECTION_STRING)
    container_client = blob_service_client.get_container_client(AZURE_STORAGE_CONTAINER_NAME)
except Exception as e:
    st.error(f"❌ Failed to connect to Azure Blob Storage: {str(e)}")
    st.stop()

# -------------------------------
# Upload to Blob Function
# -------------------------------
def upload_to_blob(file_obj, original_filename):
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        blob_name = f"{timestamp}_{original_filename}"
        blob_client = container_client.get_blob_client(blob_name)
        blob_client.upload_blob(file_obj, overwrite=True)
        return True, blob_name, None
    except Exception as e:
        return False, None, str(e)

# -------------------------------
# Header Section
# -------------------------------
st.markdown("""
    <style>
        .header-container {
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 6px;
            margin-bottom: 1.5em;
        }
        .main-title {
            font-size: 2.4em;
            font-weight: 700;
            color: #082340;
            margin: 0;
        }
        .main-title .dash {
            color: #F7630C;
        }
        .sub-header {
            font-size: 1.1em;
            color: #444;
            font-weight: bold;
            margin: 0;
        }
    </style>

    <div class="header-container">
        <div class="main-title">LossRun Claim<span class="dash">Dash</span></div>
        <div class="sub-header">Upload loss run reports, extract insights, and access real-time Power BI dashboards</div>
    </div>
""", unsafe_allow_html=True)




# -------------------------------
# Two-Column Layout
# -------------------------------
col1, col2 = st.columns([1,0.7])

# === File Upload Column ===
with col1:
    st.markdown("#### 📥 Upload PDF Files")

    uploaded_files = st.file_uploader(
        "Select one or more PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("**🚀 Upload & Process**"):
        if not uploaded_files:
            st.warning("⚠️ Please upload at least one PDF file.")
        else:
            for file in uploaded_files:
                with st.spinner(f"Uploading `{file.name}`..."):
                    success, blob_name, error = upload_to_blob(file, file.name)
                    if success:
                        st.success(f"✅ `{file.name}` uploaded successfully.")
                        st.session_state.uploaded_files_info.append({
                            "original_name": file.name,
                            "blob_name": blob_name,
                            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        })
                    else:
                        st.error(f"❌ Upload failed for `{file.name}`: {error}")

    if st.session_state.uploaded_files_info:
        st.markdown("#### 🗂️ Recent Uploads")
        for info in reversed(st.session_state.uploaded_files_info[-5:]):
            st.markdown(f"- `{info['original_name']}` → `{info['blob_name']}` (`{info['timestamp']}`)")

# === Dashboard Column ===
with col2:
    st.markdown("""
    <style>
        .dashboard-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-top: 10px;
        }

        .dashboard-container img {
            width: 200px; /* Increased width for zoom effect */
            height: auto;
            filter: contrast(1.7) brightness(1) saturate(3);
            transition: transform 0.3s ease, filter 0.3s ease;
        }

        .dashboard-button {
            padding: 14px 26px;
            font-size: 16px;
            font-weight: bold;
            background-color: #082340;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            transition: background-color 0.3s ease;
        }

        .dashboard-button:hover {
            background-color: #0a2e55;
        }
    </style>

    <div class="dashboard-container">
        <img src="https://raw.githubusercontent.com/6-0223xE22/Images/main/Logo.png" alt="Dashboard Logo">
        <a href="https://app.powerbi.com/reportEmbed?reportId=8c7a6109-a2a7-4ff2-825f-69c746d5fdd7&autoAuth=true&ctid=b727a530-a0d5-4fb8-bd40-d8f9763e97db"
           target="_blank">
            <button class="dashboard-button">🔍 Open Dashboard in Power BI</button>
        </a>
    </div>
""", unsafe_allow_html=True)
    st.markdown("""
    <style>
        .caption-container {
            text-align: center;
            margin-top: 20px;
            font-size: 0.9em;
            color: #666;
            font : 'Consolas', monospace;
        }
    </style>
    <div class="caption-container">
        ⚠️ Dashboard access requires a valid Coforge ID and a PowerBI Pro License.
    </div>
    """, unsafe_allow_html=True)


# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color: gray;'>© 2025 Coforge | Internal Use Only</div>",
    unsafe_allow_html=True
)
