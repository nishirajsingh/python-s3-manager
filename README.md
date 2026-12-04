# Python S3 Manager

**Author:** Nishiraj  
A simple Python script built with `boto3` to manage AWS S3 buckets and files in the `ap-southeast-2` (Sydney) region.

## What This Script Does
1. Connects to AWS S3 in `ap-southeast-2`.
2. Lists all existing S3 buckets in your AWS account.
3. Creates a new, uniquely named S3 bucket (`nishiraj-s3-manager-<random-id>`).
4. Creates a local `sample.txt` file and uploads it to the bucket.
5. Lists the files inside the bucket.
6. Deletes the uploaded file from S3.
7. Empties and deletes the S3 bucket, then removes the local `sample.txt` file.

## Prerequisites
- Python 3.8 or higher
- AWS CLI installed and configured (`aws configure`)
- An AWS IAM user with S3 permissions (`s3:ListAllMyBuckets`, `s3:CreateBucket`, `s3:PutObject`, `s3:ListBucket`, `s3:DeleteObject`, `s3:DeleteBucket`)

## Setup & How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/nishirajsingh/python-s3-manager.git
   cd python-s3-manager
   ```

2. **Install `boto3`:**
   ```bash
   pip install boto3
   ```

3. **Configure your AWS credentials:**
   ```bash
   aws configure
   ```
   Enter your **AWS Access Key ID**, **AWS Secret Access Key**, default region (`ap-southeast-2`), and output format (`json`).

4. **Run the script:**
   ```bash
   python app.py
   ```

## How AWS Authentication Works
No AWS access keys or secrets are written inside the Python code. When `boto3.client("s3")` runs, it automatically finds your credentials using the **AWS Default Credential Provider Chain**:
1. **Environment variables** (`AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`).
2. **AWS credentials file** (`~/.aws/credentials`), which is created when you run `aws configure`.
3. **IAM Roles** (if running on AWS services like EC2 or Lambda).

This keeps your AWS keys safe and prevents accidental leaks when pushing code to GitHub.

## Output Screenshot
<img width="898" height="308" alt="Screenshot 2026-12-04 165435" src="https://github.com/user-attachments/assets/598b010e-f9f0-448b-b456-d4f82a49a094" />


