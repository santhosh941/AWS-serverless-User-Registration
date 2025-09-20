# AWS-serverless-User-Registration
Serverless User Registration – AWS Lambda, API Gateway, DynamoDB

Project Overview

This project implements a serverless user registration system using AWS managed services.
The workflow is completely serverless — no EC2 or traditional servers are required.

Users can send registration details through an API endpoint. The request is processed by AWS Lambda and stored in Amazon DynamoDB. Access is managed with proper IAM roles and policies.

Architecture

Components used:

API Gateway – Exposes a RESTful endpoint for user registration (e.g., POST /register).

Lambda Function – Processes the incoming request, validates data, and inserts into DynamoDB.

IAM Role & Policy – Grants the Lambda function permissions to write to DynamoDB.

DynamoDB Table – Stores user registration details (e.g., Email,fullname, lastname, address,pincode, city, mobile number etc...).

Workflow:

Client sends POST /register request with JSON payload (user details).

API Gateway triggers the Lambda function.

Lambda validates input and inserts data into DynamoDB.

A success response is returned to the client.
