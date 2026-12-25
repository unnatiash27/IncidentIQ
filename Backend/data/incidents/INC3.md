# Incident ID: INC-003

## Title
Application Returning HTTP 500 Error

## Technology
Java, Apache Tomcat

## Error
HTTP 500 Internal Server Error

## Description
Users are unable to access the application because the server returns an HTTP 500 response.

## Root Cause
An unhandled application exception occurred during request processing.

## Resolution
1. Review application logs and Tomcat logs.
2. Identify the exception and its stack trace.
3. Check recent application deployments and configuration changes.
4. Fix the underlying application error.
5. Redeploy through the approved deployment process.

## Verification
Access the affected endpoint and verify that it returns the expected response without server errors.

## Keywords
Java, Tomcat, HTTP 500, application error, exception, deployment
