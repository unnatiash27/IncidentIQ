# Incident ID: INC-004

## Title
DNS Resolution Failure

## Technology
Networking, Linux

## Error
Temporary failure in name resolution

## Description
The application server cannot resolve the hostname of an external service.

## Root Cause
The configured DNS resolver was unavailable or incorrectly configured.

## Resolution
1. Verify the hostname spelling.
2. Inspect DNS configuration.
3. Check network connectivity to the configured DNS resolver.
4. Use nslookup or dig to investigate hostname resolution.
5. Escalate resolver issues to the network team if necessary.

## Verification
Confirm that the hostname resolves to the expected IP address and retry the application connection.

## Keywords
DNS, networking, hostname, resolution failure, Linux, connectivity

