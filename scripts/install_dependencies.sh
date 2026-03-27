#!/bin/bash
sudo yum update -y
sudo yum install python3-pip -y
pip3 install flask boto3 pymysql
