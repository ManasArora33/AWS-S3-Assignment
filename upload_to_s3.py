import boto3
import os
from botocore.exceptions import NoCredentialsError, ClientError

# Create S3 client
s3 = boto3.client("s3")


def upload_file(bucket_name, file_path):
    try:
        # Check if file exists
        if not os.path.isfile(file_path):
            raise FileNotFoundError

        # Extract filename from the path
        file_name = os.path.basename(file_path)

        # Upload file to S3
        s3.upload_file(file_path, bucket_name, file_name)
        print(f"\n✅ '{file_name}' uploaded successfully!")

        # List all files in the bucket
        print("\n📂 Files in the bucket:")
        response = s3.list_objects_v2(Bucket=bucket_name)

        if "Contents" in response:
            for obj in response["Contents"]:
                print(f"- {obj['Key']}")
        else:
            print("Bucket is empty.")

        # Generate a pre-signed URL (valid for 1 hour)
        url = s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": bucket_name,
                "Key": file_name
            },
            ExpiresIn=3600
        )

        print("\n🔗 Pre-Signed URL (Valid for 1 hour):")
        print(url)

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the file path.")

    except NoCredentialsError:
        print("❌ Error: AWS credentials not found.")

    except ClientError as e:
        print("\n❌ AWS Client Error:")
        print(e)

    except Exception as e:
        print("\n❌ Unexpected Error:")
        print(e)


def main():
    print("=" * 50)
    print("Amazon S3 File Upload using Boto3")
    print("=" * 50)

    bucket_name = input("Enter S3 Bucket Name: ").strip()
    file_path = input("Enter Full File Path: ").strip()

    upload_file(bucket_name, file_path)


if __name__ == "__main__":
    main()