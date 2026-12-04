import boto3
import uuid
import os

region = "ap-southeast-2"
s3 = boto3.client("s3", region_name=region)
print("Connected to AWS S3 in region:", region)

response = s3.list_buckets()
print("\nYour S3 Buckets:")
for bucket in response["Buckets"]:
    print("-", bucket["Name"])

bucket_name = "nishiraj-s3-manager-" + str(uuid.uuid4())[:8]
print("\nCreating bucket:", bucket_name)

s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={"LocationConstraint": region}
)
print("Bucket created!")

file_name = "sample.txt"
with open(file_name, "w") as file:
    file.write("Hello AWS! Uploaded by Nishiraj.")

s3.upload_file(file_name, bucket_name, file_name)
print("File uploaded:", file_name)

objects = s3.list_objects_v2(Bucket=bucket_name)
print("\nFiles inside bucket:")
if "Contents" in objects:
    for obj in objects["Contents"]:
        print("-", obj["Key"])

s3.delete_object(Bucket=bucket_name, Key=file_name)
print("\nDeleted file:", file_name)

remaining = s3.list_objects_v2(Bucket=bucket_name)
if "Contents" in remaining:
    for obj in remaining["Contents"]:
        s3.delete_object(Bucket=bucket_name, Key=obj["Key"])

s3.delete_bucket(Bucket=bucket_name)
print("Deleted bucket:", bucket_name)

os.remove(file_name)
