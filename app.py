from azure.storage.blob import BlobServiceClient
import os

# -------------------------
# Azurite connection string
# -------------------------
connection_string = (
    "DefaultEndpointsProtocol=http;"
    "AccountName=devstoreaccount1;"
    "AccountKey=Eby8vdM02xNOcqFlqUwJPLlmEtlCDXJ1OUzFT50uSRZ6IFsuFq2UVErCz4I6tq/K1SZFPTOtr/KBHBeksoGMGw==;"
    "BlobEndpoint=http://127.0.0.1:10000/devstoreaccount1;"
)

# -------------------------
# Create BlobServiceClient
# -------------------------
blob_service_client = BlobServiceClient.from_connection_string(connection_string)

container_name = "my-container"
blob_name = "sample.txt"

# -------------------------
# Create container
# (Container is same as S3 bucket)
# -------------------------
container_client = blob_service_client.get_container_client(container_name)
try:
    container_client.create_container()
except Exception:
    pass  # container already exists

# -------------------------
# Upload file
# -------------------------
with open("sample.txt", "w") as f:
    f.write("Hello from Azurite (Azure Blob local)")

with open("sample.txt", "rb") as data:
    container_client.upload_blob(name=blob_name, data=data, overwrite=True)

print("File uploaded")

# -------------------------
# Download all blobs from container
# -------------------------
download_folder = "download"
os.makedirs(download_folder, exist_ok=True)

# List all blobs in container (same as listing objects in S3 bucket)
for blob in container_client.list_blobs():
    blob_client = container_client.get_blob_client(blob.name)
    
    # Download blob content
    content = blob_client.download_blob().readall()

    # Save locally
    file_path = os.path.join(download_folder, blob.name)
    with open(file_path, "wb") as file:
        file.write(content)

    print(f"Downloaded: {blob.name}")

print("All files downloaded to download/ folder")
