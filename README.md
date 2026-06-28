# AWS S3 File Upload Assignment

## Student Details

**Name:** Manas Arora

**Course:** Cloud Computing Course

---

## Assignment Objective

Develop a Python application using the AWS SDK (boto3) to upload a local file to an Amazon S3 bucket. The application accepts the bucket name and local file path as user input, uploads the file, lists the objects present in the bucket, handles common exceptions, and generates a pre-signed URL for temporary access.

---

## Features Implemented

- Accepts Amazon S3 bucket name as input.
- Accepts local file path as input.
- Uploads the specified file to the S3 bucket.
- Displays a success message after successful upload.
- Lists all objects available in the bucket.
- Handles common exceptions such as invalid file path, missing AWS credentials, and AWS service errors.
- Generates a pre-signed URL valid for one hour (Bonus Task).

---

## Files Included

```
upload_to_s3.py      - Python source code
README.md            - Assignment documentation
image.png            - screenshot of file in s3
sample.txt           - file uploaded to s3
demo.txt             - file uploaded to s3
```

---

## Output

After execution, the program:

1. Uploads the selected file to the specified S3 bucket.
2. Displays a success message.
3. Lists all objects present in the bucket.
4. Generates a temporary pre-signed URL for accessing the uploaded file.

---

## Screenshot

The screenshot showing the uploaded file in the Amazon S3 bucket.

![Uploaded File to s3](/image.png)

---

## Screen Recording

Video Demonstration:

**Google Drive Link:** *https://drive.google.com/file/d/1EG3oJpu9F7raTrATQjf_kjyudU-VMXBD/view?usp=sharing*

---

## Learning Outcome

Through this assignment, I learned:

- Creating and configuring an Amazon S3 bucket.
- Using AWS CLI and IAM credentials to access AWS services.
- Uploading files programmatically using the boto3 SDK.
- Listing objects stored in an S3 bucket.
- Implementing exception handling while interacting with AWS services.
- Generating pre-signed URLs for secure temporary file access.

---

## Conclusion

This assignment demonstrates the integration of Python with Amazon S3 using the boto3 library. The implemented solution successfully fulfills all the required objectives, including file upload, object listing, exception handling, and generation of a pre-signed URL.