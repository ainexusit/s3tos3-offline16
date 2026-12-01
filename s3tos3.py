import json
import boto3

client = boto3.client(
    's3',
    aws_access_key_id='',
    aws_secret_access_key='',
    region_name='ap-south-1'  # Optional: specify your target AWS region
)
bucketname = 'ainexusit-offline16-projectdata'
destination_bucket = 'ainexusit-offline16-projectdata-destination'


def copy_object_into_destination_bucket(filename):
    response = client.copy_object(Bucket='{}'.format(destination_bucket),
                                  CopySource='/{}/{}'.format(bucketname, filename), Key='{}'.format(filename))


def delete_object_from_source_bucket(filename):
    response = client.delete_object(Bucket='{}'.format(bucketname), Key='{}'.format(filename))


def get_files_from_s3():
    response = client.list_objects(Bucket='{}'.format(bucketname))
    for obj in response['Contents']:
        filename = obj['Key']
        copy_object_into_destination_bucket(filename)
        print("File {} moved successfully".format(filename))
        delete_object_from_source_bucket(filename)
        print("File {} deleted successfully".format(filename))


def main():

    get_files_from_s3()

if __name__ == '__main__':
    main()